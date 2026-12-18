#!/usr/bin/env python3
"""Google Search Console API client for the seo-aeo-geo skill. Stdlib only.
Fallback only: prefer the OpenPanel MCP gsc_* tools when they cover the question.

Usage:
  gsc.py properties                                   # list verified properties
  gsc.py query [PROPERTY] [--days 28] [--dimensions query|page|query,page]
               [--limit 50] [--opportunities] [--page-filter SUBSTR]
               [--scope overall|generativeAi] [--type web|webMultimodal|discover|image|video|news|googleNews]
  gsc.py sitemaps [PROPERTY]
  gsc.py inspect URL [PROPERTY]

PROPERTY is a GSC property id: "sc-domain:example.com" or "https://example.com/".
If omitted, discovered from the nearest .claude/seo/gsc.json (walking up from cwd):
  {"property": "sc-domain:example.com"}

--scope generativeAi (API field added 2026-12-09, data from 2026-05-18) returns only
AI Overviews / AI Mode / Discover gen-AI performance. Position is not returned with it, and
the query dimension may be unavailable (secondary reports); use page/country/device/date.

Auth: $GSC_ACCESS_TOKEN if set, else the EXISTING gcloud ADC token
(`gcloud auth application-default print-access-token`). Never run
`gcloud auth application-default login --scopes=...` from an agent: Google blocks restricted
scopes on gcloud ADC and it can break working credentials. Auth setup lives in the wiki:
~/Desktop/root/wiki/shared/infra-analytics.md. Output: JSON to stdout.
"""
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta

WEBMASTERS = "https://www.googleapis.com/webmasters/v3"
SEARCHCONSOLE = "https://searchconsole.googleapis.com/v1"

GCLOUD_CANDIDATES = [
    "gcloud",
    "/opt/homebrew/bin/gcloud",
    "/opt/homebrew/share/google-cloud-sdk/bin/gcloud",
    "/usr/local/bin/gcloud",
    os.path.expanduser("~/google-cloud-sdk/bin/gcloud"),
]


def die(msg: str, code: int = 1):
    print(json.dumps({"error": msg}), file=sys.stderr)
    sys.exit(code)


def get_token() -> str:
    tok = os.environ.get("GSC_ACCESS_TOKEN")
    if tok:
        return tok.strip()
    for cand in GCLOUD_CANDIDATES:
        path = shutil.which(cand) if "/" not in cand else (cand if os.path.exists(cand) else None)
        if not path:
            continue
        try:
            out = subprocess.run(
                [path, "auth", "application-default", "print-access-token"],
                capture_output=True, text=True, timeout=30,
            )
        except Exception:
            continue
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
        err = out.stderr.strip()
        if "application-default" in err or "credentials" in err.lower():
            die("No usable Application Default Credentials. Do NOT re-login with --scopes; "
                "follow the auth notes in ~/Desktop/root/wiki/shared/infra-analytics.md "
                "or set $GSC_ACCESS_TOKEN.")
    die("gcloud not found and $GSC_ACCESS_TOKEN not set. See ~/Desktop/root/wiki/shared/infra-analytics.md")


def get_quota_project() -> str | None:
    """The API requires a quota project; gcloud stores it in the ADC file but a raw
    bearer token doesn't carry it — we must send X-Goog-User-Project ourselves."""
    env = os.environ.get("GOOGLE_CLOUD_QUOTA_PROJECT")
    if env:
        return env
    adc = os.path.expanduser("~/.config/gcloud/application_default_credentials.json")
    try:
        return json.load(open(adc)).get("quota_project_id")
    except (OSError, json.JSONDecodeError):
        return None


def find_property(explicit: str | None) -> str:
    if explicit:
        return explicit
    d = os.getcwd()
    while True:
        cfg = os.path.join(d, ".claude", "seo", "gsc.json")
        if os.path.exists(cfg):
            try:
                prop = json.load(open(cfg)).get("property")
                if prop:
                    return prop
            except json.JSONDecodeError:
                die(f"Invalid JSON in {cfg}")
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    die("No property given and no .claude/seo/gsc.json found walking up from cwd. "
        "Pass the property explicitly (e.g. sc-domain:example.com) or create the config.")


def call(method: str, url: str, token: str, body: dict | None = None) -> dict:
    req = urllib.request.Request(url, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    quota = get_quota_project()
    if quota:
        req.add_header("X-Goog-User-Project", quota)
    data = None
    if body is not None:
        req.add_header("Content-Type", "application/json")
        data = json.dumps(body).encode()
    try:
        with urllib.request.urlopen(req, data=data, timeout=45) as resp:
            payload = resp.read().decode()
            return json.loads(payload) if payload.strip() else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode()[:600]
        hints = {
            401: "Token expired/invalid - see auth notes in wiki shared/infra-analytics.md.",
            403: "Forbidden - property not verified for this account, wrong property id, "
                 "or the API wants a quota project (X-Goog-User-Project).",
            404: "Not found — check the property id spelling (sc-domain: vs https://...).",
        }
        die(f"HTTP {e.code} from {url}: {detail} | hint: {hints.get(e.code, '')}")


def cmd_properties(token: str):
    out = call("GET", f"{WEBMASTERS}/sites", token)
    sites = [
        {"property": s.get("siteUrl"), "permission": s.get("permissionLevel")}
        for s in out.get("siteEntry", [])
    ]
    print(json.dumps({"properties": sorted(sites, key=lambda s: s["property"] or "")}, indent=2))


def cmd_query(token: str, prop: str, days: int, dimensions: list[str], limit: int,
              opportunities: bool, page_filter: str | None,
              scope: str | None = None, search_type: str | None = None):
    end = date.today() - timedelta(days=3)  # GSC data lags ~2-3 days
    start = end - timedelta(days=days)
    body: dict = {
        "startDate": start.isoformat(),
        "endDate": end.isoformat(),
        "dimensions": dimensions,
        "rowLimit": min(limit, 25000),
    }
    if search_type:
        body["type"] = search_type
    if scope:
        if scope not in ("overall", "generativeAi"):
            die("--scope must be overall or generativeAi")
        body["scope"] = scope
    if page_filter:
        body["dimensionFilterGroups"] = [{"filters": [
            {"dimension": "page", "operator": "contains", "expression": page_filter}
        ]}]
    enc = urllib.parse.quote(prop, safe="")
    out = call("POST", f"{WEBMASTERS}/sites/{enc}/searchAnalytics/query", token, body)
    rows = [
        {
            "keys": r.get("keys", []),
            "clicks": r.get("clicks", 0),
            "impressions": r.get("impressions", 0),
            "ctr": round(r.get("ctr", 0.0), 4),
            "position": (round(r["position"], 1) if "position" in r else None),
        }
        for r in out.get("rows", [])
    ]
    if opportunities:  # ranking but not winning: positions 4-20, by impressions
        rows = sorted(
            (r for r in rows if r["position"] is not None and 4 <= r["position"] <= 20),
            key=lambda r: -r["impressions"],
        )
    print(json.dumps({
        "property": prop, "startDate": body["startDate"], "endDate": body["endDate"],
        "dimensions": dimensions, "scope": scope or "overall", "type": search_type or "web",
        "opportunities_filter": opportunities,
        "row_count": len(rows), "rows": rows[:limit],
    }, indent=2))


def cmd_sitemaps(token: str, prop: str):
    enc = urllib.parse.quote(prop, safe="")
    out = call("GET", f"{WEBMASTERS}/sites/{enc}/sitemaps", token)
    maps = [
        {
            "path": m.get("path"),
            "lastSubmitted": m.get("lastSubmitted"),
            "lastDownloaded": m.get("lastDownloaded"),
            "isPending": m.get("isPending"),
            "errors": m.get("errors"),
            "warnings": m.get("warnings"),
            "contents": m.get("contents"),
        }
        for m in out.get("sitemap", [])
    ]
    print(json.dumps({"property": prop, "sitemaps": maps}, indent=2))


def cmd_inspect(token: str, prop: str, url: str):
    body = {"inspectionUrl": url, "siteUrl": prop}
    out = call("POST", f"{SEARCHCONSOLE}/urlInspection/index:inspect", token, body)
    res = out.get("inspectionResult", {})
    idx = res.get("indexStatusResult", {})
    print(json.dumps({
        "url": url,
        "verdict": idx.get("verdict"),
        "coverageState": idx.get("coverageState"),
        "indexingState": idx.get("indexingState"),
        "lastCrawlTime": idx.get("lastCrawlTime"),
        "robotsTxtState": idx.get("robotsTxtState"),
        "pageFetchState": idx.get("pageFetchState"),
        "googleCanonical": idx.get("googleCanonical"),
        "userCanonical": idx.get("userCanonical"),
        "inspectionResultLink": res.get("inspectionResultLink"),
    }, indent=2))


def main():
    args = sys.argv[1:]
    if not args or args[0] in {"-h", "--help"}:
        print(__doc__)
        sys.exit(0)
    cmd, rest = args[0], args[1:]

    def take_flag(name: str, default=None, boolean=False):
        if name in rest:
            i = rest.index(name)
            rest.pop(i)
            return True if boolean else rest.pop(i)
        return default if not boolean else False

    days = int(take_flag("--days", 28))
    dims = str(take_flag("--dimensions", "query")).split(",")
    limit = int(take_flag("--limit", 50))
    opportunities = take_flag("--opportunities", boolean=True)
    page_filter = take_flag("--page-filter")
    scope = take_flag("--scope")
    search_type = take_flag("--type")

    token = get_token()
    if cmd == "properties":
        cmd_properties(token)
    elif cmd == "query":
        cmd_query(token, find_property(rest[0] if rest else None),
                  days, dims, limit, opportunities, page_filter, scope, search_type)
    elif cmd == "sitemaps":
        cmd_sitemaps(token, find_property(rest[0] if rest else None))
    elif cmd == "inspect":
        if not rest:
            die("inspect needs a URL")
        url = rest.pop(0)
        cmd_inspect(token, find_property(rest[0] if rest else None), url)
    else:
        die(f"Unknown command: {cmd}. See --help.")


if __name__ == "__main__":
    main()
