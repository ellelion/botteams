# Mode C: live URL audit -> fix plan

Black-box audit of a live site. Evidence first: every finding quotes what was fetched. Respect
robots.txt; keep it light (about 20 requests). If the repo is also available, reconcile code and
live before writing findings, and say which side each finding came from.

## Fetch protocol

1. **Raw HTML (crawler view):** `curl -sL --compressed <url>` for the home page. Extract `<title>`,
   meta description, canonical, `<html lang>`, meta robots, OG tags, JSON-LD blocks, `h1`. Grep 2-3
   phrases visible in a browser: are they in the raw HTML?
2. **Size:** `curl -s --compressed <url> | wc -c`. Over 2 MB uncompressed = Googlebot truncates (P0).
3. **Control files:** `/robots.txt` (rules per bot: run `scripts/check_crawlers.py <domain>`;
   `Sitemap:` line; Content-Signal lines), sitemap (count URLs; spot-check 3 are 200 + self-canonical),
   `/llms.txt` (optional; `scripts/check_llms_txt.py`).
4. **Representative pages:** 3-6 by template (home, category, detail, pricing, article). Same
   extraction. Compare titles/descriptions for uniqueness.
5. **Status spot-checks:** apex <-> www (one 301), http -> https, trailing slash, garbage URL
   `/zzz-does-not-exist` returns 404 (not 200), redirect chain depth on one moved URL.
6. **Headers:** `X-Robots-Tag`, cache, compression, HSTS.
7. **AI access:** fetch the home page with the UA of OAI-SearchBot, PerplexityBot, Claude-SearchBot,
   Bingbot; record 200 vs 403/challenge (DETERMINISTIC for that fetch; real bots come from vendor
   IPs, so a pass is not full proof).
8. **Search Console gen-AI control:** included / excluded. Needs owner access (Search Console
   settings). If you cannot see it, write "not assessed" and list it under owner input.
9. **Measured data (if access):** `seo.py doctor <site>`, then GSC overall + `generativeAi` scope,
   URL Inspection for key URLs, Bing AI Performance, AI-referrer sessions.
10. **Performance (optional):** PSI/CrUX field data or Lighthouse lab. If not measured, write
   "not measured". Never estimate CWV.

## Report template

```markdown
# SEO/AEO/GEO fix plan - <domain> - <date>

## Executive summary
3-6 sentences: state, the 2-3 things that matter most, effort. Say what was measured vs estimated.

## Scorecard
| Area | State | Evidence | Label |
(Indexability & crawl · Rendering/content in HTML · Page size · Metadata · Content & semantics ·
 Structured data · AI-engine access (robots, WAF, GSC gen-AI control) · Measured visibility ·
 Performance · Web<->app)
State: solid / gaps / broken / not assessed

## Findings
### P0 - blocks indexing or AI visibility
### P1 - costs rankings or citations
### P2 - polish
Each: What (one line) · Evidence (exact fetched value) · Why it matters (one line) ·
Fix (file-level if repo known) · Verify (command) · Label (DETERMINISTIC/ESTIMATE/MEASURED)

## Quick wins (<= 1 hour total)
## Needs owner input
(GSC gen-AI control state, WAF/CDN bot settings, logs, real entity data, training-bot policy, app IDs)
## What we could not measure
## Fix prompt
Copy-paste prompt for a coding session in the site's repo: fixes in priority order, file targets,
verification steps, report back against this plan.
```

## Honesty rules

- Only claim what was fetched; quote it. "Not assessed" beats a guess.
- No traffic, ranking or CWV numbers unless measured; name tool and date.
- No promises ("this will rank #1"). Expected direction only.
- A failed or blocked fetch is itself a finding (bot blocking is a signal). Never score a page from
  a cache snippet.
