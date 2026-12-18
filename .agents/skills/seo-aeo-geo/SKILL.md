---
name: seo-aeo-geo
description: >-
  Use when writing or reviewing ANY code or content that search engines or AI answer engines can
  reach (public pages, routes, layouts, shared components, metadata, sitemaps, robots, redirects,
  slugs, status codes, headers, SSR/CSR choices) even when the task never mentions SEO; when auditing
  a repo or live URL for SEO/AEO/GEO ("why isn't this ranking", "will ChatGPT cite us"); for AI
  visibility, citations, AI crawlers, robots/AI opt-outs, llms.txt; for keyword research, SERP reads,
  clustering, cannibalization, content briefs, intent locks; for Search Console, Bing Webmaster,
  GA4/OpenPanel or AI-referral measurement; for backlinks, digital PR, mentions; and for app-store
  listings (fastlane, AASA, assetlinks). Internal-only surfaces (admin, auth-gated apps, internal
  APIs, CLIs, tests, emails) are out of scope.
---

# seo-aeo-geo

One skill for SEO (rank in Google/Bing), AEO/GEO (be cited by AI answer engines), keyword and SERP
data, measurement, off-page and ASO. This file is the router. Load only the reference the task needs.

## Step 0 - Relevance gate (always, about 10 seconds)

- **In scope:** anything a crawler or AI engine can fetch: public pages/routes/templates, components
  they render, head/metadata, robots/sitemap, redirects/slugs/status codes, public response headers,
  images/fonts on public pages, app-store metadata files. Also: keyword, SERP, measurement and
  off-page tasks.
- **Out of scope:** admin panels, apps behind auth, internal APIs, CLIs, tests, migrations, emails,
  infra. If the task is fully out of scope, write one line `seo-aeo-geo: skipped (internal surface)`
  and do the task normally. Never pad internal work with SEO.
- **Gray zones:** login/signup/404 are public URLs: keep them clean and noindexed, do not optimize.
  Docs and blogs are fully in scope. ASO applies only when app-store surfaces exist.
- The gate is per task, not per repo. "Add CSV export to admin" in a marketing repo = skip.

## Site overlay (bindings live outside this skill)

If the repo has `.agents/skills/<site>-seo/` or `.claude/seo/`, load it for property IDs, routes,
build commands and ship gates. This skill holds mechanics only. Mutable account/spend/credential
state lives in the wiki (see Data sources). Respect a project's own ship gate.

## Modes

| Mode | Trigger | Load | Tools | Hard gate |
|---|---|---|---|---|
| **A Diff guard** | Code change on a public surface | Table below; depth: `technical/*` for the touched area | `curl`, build output | Check changed files only. Fix trivial gaps in place; flag bigger items in one short paragraph |
| **B Repo audit** | "audit this repo for SEO/AEO" | `technical/crawl-index.md`, `technical/rendering.md`, `technical/structured-data.md`, `architecture/site-graph-templates.md`, `audit/repo-audit.md` (+ `technical/nextjs.md`, `aso.md` if relevant) | `rg`, build, `curl` | Reconcile code with the live site before calling anything "missing" |
| **C Live URL audit** | A URL + "why not ranking / cited" | `audit/url-audit.md`, `geo/crawlers-and-controls.md` | `curl`, OpenPanel `gsc_*`, `scripts/check_crawlers.py` | Quote fetched evidence for every finding. Check the GSC "Search generative AI" control or write "not assessed" |
| **D New page / keywords / ownership** | New route, retarget, brief, clustering, "pages compete" | `architecture/query-ownership.md`, `data/keywords-serp.md` (+ `content/citable-content.md` for copy) | OpenPanel `gsc_get_cannibalization`, DataForSEO MCP, `ellelion-keywords` | No new indexable URL without an owner check and an intent lock |
| **E AI visibility + measurement** | AI citations, crawlers, llms.txt, GSC/Bing/AI reports, +14/+28 d checks | `geo/how-ai-search-works.md` first, then `geo/crawlers-and-controls.md`, `geo/llms-txt.md`, `data/measurement.md` | `seo.py doctor`, OpenPanel, GA4 MCP, DataForSEO MCP, Cloudflare MCP | Run `seo.py doctor` before any wiring claim. Presence ladder, per-engine view |
| **F Off-page** | Links, PR, mentions, community, source gaps | `offpage/authority.md` | DataForSEO backlinks + LLM mentions | Drafts only. Send, post or submit only with explicit user approval |

ASO (store listings, fastlane, AASA, assetlinks): `aso.md`. Prose quality: `write-content` and
`human-voice` own the craft; they read this skill for search rules.

### Mode A diff table

| Diff touches | Check |
|---|---|
| New/edited public page | Unique title + description; one `h1`; primary content in **server HTML**; image `alt`; descriptive anchors; in sitemap |
| Root layout / head | `<html lang>`, `metadataBase` + self-canonical, Open Graph, viewport |
| URLs, slugs, redirects | 301/308 permanent; old URLs redirected; sitemap updated |
| Error/empty states | Real 404/410, never a 200 "Loading..." shell (soft 404) |
| Rendering (`'use client'`, client fetch) | Content stays server-rendered; interactivity in leaf components |
| Page weight | HTML under 2 MB uncompressed (Googlebot truncates past 2 MB) |
| Images / fonts / scripts | Dimensions set; hero not lazy-loaded; self-hosted fonts |
| robots / sitemap / headers | Crawl not broken; noindex pages stay crawlable; `X-Robots-Tag` sane; no `max-snippet:0` by accident |
| Structured data | JSON-LD matches **visible** content; no invented ratings/reviews/placeholders |
| Store metadata / AASA / assetlinks | `aso.md` |

## Non-negotiables

1. **No fabrication.** No invented ratings, reviews, testimonials, stats, authors, dates or `sameAs`
   profiles, in copy or JSON-LD. Unknowns stay out and become owner questions.
2. **Label every finding** DETERMINISTIC (read directly), ESTIMATE (inference, with basis) or
   MEASURED (real data, tool + date named). Never show an ESTIMATE as MEASURED.
3. **Numbers come from `references/content/evidence-base.md`** with source and date, or from a live
   tool call you name. No number from memory.
4. **Google facts newer than this skill's verified date:** check the Search Central changelog
   (https://developers.google.com/search/updates) before you assert them.
5. **Absence of a record is not absence.** Run `python3 ~/.claude/seo/seo.py doctor <site>` or the
   real API before you say a property, tool or integration is missing.
6. **One intent = one canonical URL.** Volume never authorizes a second page for a served intent.
7. **No guarantees.** No ranking/citation promises, no ROI tables, no single global "GEO score".
8. **Paid tools:** DataForSEO calls go in `shared/spend-log.md`; stop at the user's budget or $5.

## Data sources (check a path exists before you cite it)

| Source | Use for |
|---|---|
| OpenPanel MCP `gsc_*` (`gsc_get_overview`, `gsc_get_top_queries`, `gsc_get_query_opportunities`, `gsc_get_cannibalization`, `gsc_get_page_details`) + analytics tools | GSC queries/pages, cannibalization, AI-referrer sessions |
| DataForSEO MCP (`api_request`) | SERP, AI Overview, AI Mode, LLM mentions/responses, keyword overview, backlinks |
| GA4 MCP | Sites that still run GA4 (AI Assistant channel) |
| Cloudflare API MCP | WAF/bot rules, bot traffic by user agent |
| `python3 ~/.claude/seo/seo.py doctor <site>` | Real wiring state: GSC, Bing, Yandex, OpenPanel |
| `ellelion-keywords doctor` / `ideas` | Google Ads keyword ideas, only when the wiki gate says ready |
| `scripts/gsc.py` (this skill) | GSC fallback: URL Inspection, sitemaps, `--scope generativeAi` |
| `~/Desktop/root/wiki/shared/seo-aeo-geo.md` | Portfolio policy + day-1 checklist |
| `~/Desktop/root/wiki/shared/infra-analytics.md` | Which analytics/webmaster accounts exist, auth paths |
| `~/Desktop/root/wiki/shared/google-ads-keyword-api.md` | Ads API access state, DataForSEO keyword path |
| `~/Desktop/root/wiki/shared/spend-log.md` | Log every paid data pull |
| `~/Desktop/root/wiki/shared/secrets-inventory.md` | Where credentials live (never copy values) |
| `~/Desktop/root/wiki/raw/google-search-dossier/` | Local Google docs mirror, snapshot 2026-07-06. Verify newer facts live |

## Reference map

- Technical: `references/technical/` - `crawl-index.md`, `rendering.md`, `sitemaps-indexnow.md`,
  `structured-data.md`, `core-web-vitals.md`, `nextjs.md`
- Architecture: `references/architecture/` - `query-ownership.md`, `site-graph-templates.md`
- GEO: `references/geo/` - `how-ai-search-works.md`, `crawlers-and-controls.md`, `llms-txt.md`
- Content: `references/content/` - `citable-content.md`, `evidence-base.md`
- Off-page: `references/offpage/authority.md`
- Data: `references/data/` - `keywords-serp.md`, `measurement.md`
- Audit: `references/audit/` - `url-audit.md`, `repo-audit.md`
- ASO: `references/aso.md`
- Scripts: `scripts/check_crawlers.py`, `scripts/check_llms_txt.py`, `scripts/gsc.py`
- Evals: `evals/evals.json`

---
verified: 2026-12-18 · re-verify by: 2027-03-18
