# Measurement and reporting (SEO + AI visibility)

Verified 2026-12-18. First rule: **run `python3 ~/.claude/seo/seo.py doctor <site>` before any
claim that a tool is or is not wired.** It checks GSC, Bing, Yandex and OpenPanel against the
accounts. A missing registry entry or a missing verification meta tag is not proof of absence.
Account details: `~/Desktop/root/wiki/shared/infra-analytics.md`.

## 1. Labels

- **DETERMINISTIC:** read directly (robots rules, status codes, schema present, HTML content).
- **ESTIMATE:** inference with stated basis (citation readiness, off-site gap, likely presence).
- **MEASURED:** real data; name tool, property, date range, market. Not producible from on-page signals.

Evidence tiers for AI visibility:
1. First-party MEASURED: GSC (overall + `generativeAi` scope), Bing AI Performance, analytics
   AI-referrer sessions + conversions, server/CDN bot logs.
2. Sampled MEASURED (paid/quota): DataForSEO AI Overview / AI Mode / LLM Responses pulls, GSC URL
   Inspection.
3. Modeled ESTIMATE: DataForSEO LLM Mentions volumes, Ads no-spend buckets, small manual prompt tests.

## 2. Google Search Console

**UI (Search generative AI performance report, support.google.com/webmasters/answer/16984139):**
- Covers AI Overviews and AI Mode (separate Discover gen-AI report: answer/16983858). Excludes the
  Gemini app and Search Labs. Sites excluded via the gen-AI control may not see it.
- Timeline: launched 2026-06-03 with impressions for a subset of sites; all sites worldwide
  2026-08-31; clicks, CTR, AI query groups and impression share (Insights) added 2026-12-01.
- `googsrc=ai-uk` URL parameter identifies UK traffic from gen-AI features (changelog 2026-12-01).
  Google documented Search referrer identification on 2026-11-12.

**API (Search Analytics `searchanalytics.query`,
https://developers.google.com/webmaster-tools/v1/searchanalytics/query):**
- `scope`: `overall` (default, includes gen-AI features) or `generativeAi` (gen-AI only). Supported
  with `type` = `web`, `webMultimodal`, `discover`. Gen-AI data from 2026-05-18.
- With `generativeAi`, position is not returned. Secondary reports (2026-12-09 launch coverage) say
  no `query` dimension either; test before you rely on it.
- `type` values: `web`, `webMultimodal` (Lens, Circle to Search, image uploads), `image`, `video`,
  `news`, `googleNews`, `discover`. `searchType` is the deprecated name.
- 25,000 rows per request; 50,000 rows/day per property/date/type; 16 months of data. Hourly data
  covers only recent days (up to about 10).
- Limits (https://developers.google.com/webmaster-tools/limits): Search Analytics 1,200 QPM per
  site/user; URL Inspection 600 QPM and 2,000 QPD per site.
- Data lags 2-3 days; set `endDate` to today minus 3. BigQuery bulk export covers performance data
  only (no index coverage).

**Access paths:** OpenPanel MCP `gsc_*` tools first. Fallback `scripts/gsc.py` (`query`,
`--scope generativeAi`, `sitemaps`, `inspect`). Auth uses existing credentials per the wiki; never
run `gcloud auth application-default login --scopes=...` (Google blocks restricted scopes on gcloud
ADC and it can break working GSC auth).

**Use:** positions 4-20 by impressions = the work list; high impressions + low CTR at position <= 10
= title/description work; zero clicks on key pages = intent mismatch; URL Inspection = indexed or
not and why; quote numbers exactly with date range; do not trend under 2 weeks of data.

## 3. Bing Webmaster Tools

- Webmaster API (`ssl.bing.com/webmaster/api.svc/json/<Method>?apikey=`): query stats (weekly
  buckets), `GetKeyword`/`GetRelatedKeywords`, crawl stats, URL submission, quota.
- **AI Performance report** (public preview 2026-02-10; Intents, Topics, Citation Share, Compare
  added June 2026): citations in Copilot and Bing AI summaries, cited pages, grounding queries.
  No clicks. UI/CSV export; no Webmaster API method found as of 2026-12-18 (verify).

## 4. Analytics

- **OpenPanel** (MCP): referrer sessions from `chatgpt.com`, `perplexity.ai`, `claude.ai`,
  `gemini.google.com`, `copilot.microsoft.com`, plus conversions per landing page.
- **GA4** (MCP, sites that still run it): "AI Assistant" default channel, medium `ai-assistant`
  (May 2026, secondary sources). Fixed referrer list: add a custom channel rule for missing assistants.
- Referrals undercount AI influence: stripped referrers, zero-click answers. Keep bot fetches and
  human visits separate. Keep paid AI placements separate from earned ones.

## 5. Bot logs (Cloudflare API MCP or server logs)

Requests and status codes by user agent (Googlebot, Bingbot, OAI-SearchBot, GPTBot, ClaudeBot,
Claude-SearchBot, PerplexityBot, *-User). Proves real access (200 vs 403/challenge). Robots rules
alone are only intent.

## 6. Manual AI visibility measurement

- One answer is not a measurement. Visibility is a rate over a prompt distribution.
- Prompt set: 30-50 prompts to start (about 5 per category: discovery, comparison, use case,
  accuracy, problem, alternative, objection, integration). Separate branded (accuracy) from
  unbranded (discovery) prompts.
- 3-5 surfaces, repeated runs for key prompts. Record per run: prompt, engine, tier/account state,
  date, location, presence ladder state, recommendation strength, competitors, cited URLs, accuracy
  issues, action.
- Report rates ("named in 14 of 20 runs"), per engine, with the exact experience measured (free vs
  paid tier, logged in or out). Never generalize across tiers.
- Paired test per buying decision: Google organic domains in order; AI recommended products;
  AI cited sources. Classify gaps: missing decision page / weak evidence / missing third-party support.
- Re-measure monthly or after big changes.

## 7. Post-change checks (+14 / +28 days)

Per changed URL: GSC clicks/impressions/position (overall and `generativeAi`), Bing AI citations,
AI-referrer sessions, conversions. Each number with source and date range. Note any core update in
the window.

## 8. Report rules

- State what was measured vs estimated in the first paragraph.
- Per-engine presence read on the ladder (cited > named > considered > missing), labeled.
- DETERMINISTIC findings as fact; ESTIMATE with basis; a "what we could not measure" section.
- Action order: measure -> clarify positioning -> fix crawl/access -> fix off-site sources -> create
  decision-stage content -> track.
- Refuse: fabricated ROI tables, outcome guarantees, a single global score shown as measured,
  pricing tied to a score, scores for pages that could not be fetched, causal claims from correlation.
