#!/usr/bin/env python3
"""
check_crawlers.py - DETERMINISTIC AI/search crawler access check from robots.txt.

Reports, per bot, whether a path (default "/") is allowed by robots.txt, using
RFC 9309 matching:
  * a crawler obeys ONLY the most specific group that names it (its own
    user-agent group); the "*" group applies only when no group names it;
  * all groups that name the same user-agent are merged;
  * within the group, the longest matching rule wins; on a tie, Allow wins;
  * "*" wildcards and a trailing "$" anchor are supported in paths.

Flags the costly mistake: blocking a SEARCH-INDEX bot (gates AI citations)
while only meaning to opt out of TRAINING.

This reads robots.txt only. It does NOT test CDN/WAF blocks, rendering, the
Google Search Console "Search generative AI" control, or real citations.

Stdlib only. Usage:
  python3 check_crawlers.py example.com [--path /some/page]
  python3 check_crawlers.py --file ./robots.txt [--path /x]   # local fixture
Bot list verified 2026-12-18 against vendor docs (see
references/geo/crawlers-and-controls.md).
"""
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse

# (token, vendor, category, note)
BOTS = [
    # search-index: blocking these COSTS search visibility / AI citations
    ("Googlebot", "Google", "search-index", "Search + AI Overviews/AI Mode"),
    ("Bingbot", "Microsoft", "search-index", "Bing + Copilot grounding"),
    ("OAI-SearchBot", "OpenAI", "search-index", "ChatGPT search"),
    ("Claude-SearchBot", "Anthropic", "search-index", "Claude search"),
    ("PerplexityBot", "Perplexity", "search-index", "Perplexity search"),
    ("Applebot", "Apple", "search-index", "Siri/Spotlight/Safari"),
    # user-initiated fetchers
    ("ChatGPT-User", "OpenAI", "user-fetch", "OpenAI: robots rules may not apply"),
    ("Claude-User", "Anthropic", "user-fetch", "Anthropic: honors robots.txt"),
    ("Perplexity-User", "Perplexity", "user-fetch", "Perplexity: generally ignores robots.txt"),
    # training / AI-use: blocking does NOT cost citations
    ("GPTBot", "OpenAI", "training", ""),
    ("ClaudeBot", "Anthropic", "training", ""),
    ("CCBot", "Common Crawl", "training", ""),
    ("Bytespider", "ByteDance", "training", ""),
    ("Google-Extended", "Google", "control-token", "Gemini training+grounding, NOT Search/AIO"),
    ("Applebot-Extended", "Apple", "control-token", "Apple model training"),
    ("__usage_ai-training", "IETF aipref", "control-token", "training preference; Google: early 2027"),
    # other
    ("OAI-AdsBot", "OpenAI", "other", "ChatGPT ad landing-page checks"),
    ("GoogleOther", "Google", "other", "generic non-Search fetches"),
    ("Google-CloudVertexBot", "Google", "other", "owner-requested Vertex AI crawls"),
]


def fetch_robots(domain):
    host = urlparse(domain if "://" in domain else "https://" + domain).netloc or domain
    url = f"https://{host}/robots.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "seo-aeo-geo-robots-check/2.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return host, r.read().decode("utf-8", "replace"), None, r.status
    except urllib.error.HTTPError as e:
        return host, "", f"HTTP {e.code}", e.code
    except Exception as e:  # network error
        return host, "", str(e), None


def parse_groups(text):
    """Return {ua_lower: [(kind, path), ...]}; groups naming the same UA are merged."""
    groups = {}
    current_uas = []
    last_was_ua = False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        field, _, value = line.partition(":")
        field, value = field.strip().lower(), value.strip()
        if field == "user-agent":
            if not last_was_ua:
                current_uas = []  # a new group starts
            ua = value.lower()
            current_uas.append(ua)
            groups.setdefault(ua, [])
            last_was_ua = True
        elif field in ("allow", "disallow"):
            last_was_ua = False
            for ua in current_uas:
                groups[ua].append((field, value))
        else:
            # sitemap, crawl-delay, etc. do not end a group's UA list semantics
            # for rule collection, but a following user-agent starts a new group
            last_was_ua = False
    return groups


def select_group(groups, token):
    """RFC 9309: use the group whose UA matches the product token (case-insensitive);
    fall back to '*'. Returns (group_name, rules) or (None, [])."""
    t = token.lower()
    if t in groups:
        return t, groups[t]
    if "*" in groups:
        return "*", groups["*"]
    return None, []


def _pattern_to_regex(path):
    anchored = path.endswith("$")
    if anchored:
        path = path[:-1]
    rx = "".join(".*" if ch == "*" else re.escape(ch) for ch in path)
    return re.compile("^" + rx + ("$" if anchored else ""))


def is_allowed(rules, path="/"):
    """Longest match wins; tie -> Allow. Empty Disallow value = allow all."""
    best_len, best_kind = -1, "allow"
    for kind, pattern in rules:
        if pattern == "":
            continue  # "Disallow:" with no value matches nothing
        if _pattern_to_regex(pattern).match(path):
            plen = len(pattern)
            if plen > best_len or (plen == best_len and kind == "allow"):
                best_len, best_kind = plen, kind
    return best_kind == "allow"


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(2)
    path = "/"
    if "--path" in args:
        i = args.index("--path")
        path = args[i + 1]
        del args[i:i + 2]
    if args[0] == "--file":
        host, text = args[1], open(args[1], encoding="utf-8").read()
        err, status = None, 200
    else:
        host, text, err, status = fetch_robots(args[0])

    print(f"robots.txt for {host}  (path tested: {path})")
    if err:
        if status is not None and 400 <= status < 500:
            print(f"  robots.txt returned {err}: per RFC 9309 crawlers treat this as 'allow all'.")
        else:
            print(f"  could not read robots.txt ({err}). A 5xx can make Google stop crawling; fix it.")
        print("  Also verify the CDN/WAF does not challenge bots (not testable from robots.txt).")
        return

    groups = parse_groups(text)
    blocked_search = []
    sections = [
        ("search-index", "SEARCH-INDEX bots (blocking COSTS visibility/citations)"),
        ("user-fetch", "USER-INITIATED fetchers"),
        ("training", "TRAINING crawlers (blocking does NOT cost citations)"),
        ("control-token", "CONTROL TOKENS (not crawlers)"),
        ("other", "OTHER"),
    ]
    for cat, title in sections:
        print(f"\n  {title}:")
        for token, vendor, c, note in BOTS:
            if c != cat:
                continue
            gname, rules = select_group(groups, token)
            ok = is_allowed(rules, path)
            via = f"group '{gname}'" if gname else "no matching group"
            state = "allowed" if ok else "BLOCKED"
            print(f"    {state:8} {token} ({vendor}) via {via}" + (f"  - {note}" if note else ""))
            if cat == "search-index" and not ok:
                blocked_search.append(f"{token} ({vendor})")

    print("\n  VERDICT:")
    if blocked_search:
        print("    COSTLY: robots.txt blocks search-index bots for this path:")
        for s in blocked_search:
            print(f"      - {s}")
        print("    If you only meant to opt out of training, unblock these and block only training bots.")
    else:
        print("    No search-index bot is blocked for this path by robots.txt.")
        print("    Next: confirm 200s in CDN/WAF logs, content in raw HTML, and the Search Console")
        print("    'Search generative AI' control (needed for AI Overviews/AI Mode).")
    print("\n  NOTE: deterministic robots.txt read only; not a measurement of citations.")


if __name__ == "__main__":
    main()
