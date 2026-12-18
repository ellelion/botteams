# Keywords, SERP, clustering, AI-citation pulls

Verified 2026-12-18. Endpoint paths checked against docs.dataforseo.com (doc pages dated 2026-12-16).
Account access state, budgets and API approvals are in the wiki (never copy them here):
`~/Desktop/root/wiki/shared/google-ads-keyword-api.md`, `~/Desktop/root/wiki/shared/spend-log.md`.

## 1. Demand stack (fixed order)

1. **GSC first** for an existing site: real queries, pages, impressions, position, CTR,
   cannibalization. OpenPanel MCP `gsc_get_top_queries`, `gsc_get_query_opportunities`,
   `gsc_get_cannibalization`, `gsc_get_query_details`; fallback `scripts/gsc.py query`.
   GSC does not show demand for queries the site never surfaced for.
2. **DataForSEO MCP** for new demand, live SERPs, AI Overview / AI Mode citations, LLM mentions,
   backlinks. Paid: log every call.
3. **Bing Webmaster** `GetKeyword` / `GetRelatedKeywords` (free) as a cross-check.
4. **Google Ads keyword ideas** (`ellelion-keywords`) only when `ellelion-keywords doctor` and the
   wiki page say `ready: true` with Basic/Standard access (Explorer access cannot call
   `KeywordPlanIdeaService`). Otherwise use DataForSEO's Google Ads endpoints
   (`/v3/keywords_data/google_ads/search_volume/live`, `.../keywords_for_keywords/live`; 12 requests
   per minute live limit per the wiki page).

A purely technical fix with a known intent needs no keyword call.

## 2. Decision rules

- Volume is relative demand, not permission to publish. SERP fit, business fit and one-intent/one-URL
  win (`../architecture/query-ownership.md`).
- Ads "competition" = advertiser competition, not organic difficulty. Bid ranges = intent proxy.
- No-spend Ads volumes are bucketed ranges. Cross-check with DataForSEO Labs
  `include_clickstream_data: true` when precision matters.
- A keyword missing from a database means no data. Never invent a volume.
- For AEO/GEO, keyword data is question/entity vocabulary. It does not measure AI citations.
- Record country, language, date, source and spend state with every pull.

## 3. DataForSEO MCP

Tool `api_request` (server name varies by client, e.g. `dataforseo` or `user-dataforseo`):
`method`, `path` (`/v3/...`), `data` = a JSON array with exactly one task for Live calls.
If the MCP is not available, stop and say so. Never ask for or print credentials.

| Job | Endpoint |
|---|---|
| Google organic SERP + features (AI Overview, PAA, video...) | `POST /v3/serp/google/organic/live/advanced` |
| AI Overview loaded after first paint | same, `load_async_ai_overview: true` (extra base price) |
| Google AI Mode answer + references | `POST /v3/serp/google/ai_mode/live/advanced` |
| Keyword overview (volume, CPC, competition, trend, intent) | `POST /v3/dataforseo_labs/google/keyword_overview/live` |
| LLM mentions (counts, sources, AI search volume) | `POST /v3/ai_optimization/llm_mentions/search_mentions/live`; compare domains `.../target_metrics/live`; trend `.../historical/live` |
| Live LLM answer with citations | `POST /v3/ai_optimization/{chat_gpt,claude,gemini,perplexity}/llm_responses/live` (`web_search: true` where supported); models list via `GET .../llm_responses/models` |
| Backlinks | `POST /v3/backlinks/summary/live`, `.../referring_domains/live`, `.../backlinks/live`, `.../competitors/live`, `.../domain_intersection/live` |
| Free lookups | `GET /v3/serp/google/locations`, `/v3/serp/google/languages`, `/v3/serp/google/ai_mode/languages`, `/v3/dataforseo_labs/locations_and_languages` |

Rules for every paid call:
- Defaults: `location_code: 2840` (US), `language_code: "en"`, `device: "desktop"`, `depth: 10`.
  Change for the real market. One task per Live request.
- Accept only top-level `status_code == 20000` and, if present, `tasks[0].status_code == 20000`.
- Record `cost` if returned. The MCP may return a reduced item set without `cost`: then log the list
  price (Live Organic Advanced depth 10 was $0.002/SERP on the 2026-11-21 pricing page; flags such
  as `load_async_ai_overview`, `resolve_poisoned_results` add one base price; `calculate_rectangles`
  doubles it). Do not fire a second call to recover cost. One line per call in `shared/spend-log.md`.
- Stop and report before the running total passes the user's budget, or $5 if none was set.
- LLM Responses cost more than a SERP: state the budget before a batch.
- Do not use Ahrefs (connector removed 2026-12-18) or unvetted third-party SEO tools.
- Goto / poisoned SERPs: organic `url` can be a `google.com/goto?url=` wrap with `domain` =
  google.com. Recover the host from `website_name` / `breadcrumb`. For clustering runs set
  `resolve_goto_urls: true` (extra latency, no extra base price). If the top 10 still looks wrong,
  retry once or use `resolve_poisoned_results: true` (+1 base price) inside budget; else fall back
  to a few manual checks tagged `source=websearch`. Never lock intent on a poisoned SERP.

## 4. Workflow A: cluster by SERP overlap

Output: `seo/keyword-clusters.json` + `seo/content-map.md` in the product repo.
1. Keyword Overview for seeds; sort by volume descending.
2. Live Advanced SERP depth 10 per seed; collect top-10 URLs (recovered hosts).
3. Normalize: lowercase host, drop `www.`, query, fragment, trailing slash.
4. Compare each keyword to the **head** of each existing cluster only (highest volume first):
   3+ shared URLs = same cluster; 2 shared = same only if the dominant page type matches;
   0-1 = new cluster with this keyword as head. Comparing to any member chains unrelated intents.
5. Map clusters to existing routes and sitemap. Two of our pages in one cluster = merge (301).
   One page in two clusters = split. Every seed in exactly one cluster.

## 5. Workflow B: AI citation sources

Output: `seo/citation-gaps.md`.
1. Reuse a cached SERP for the same query + market, else pull; force late overviews with
   `load_async_ai_overview: true`. No `ai_overview` item = record `none`.
2. Collect URLs from `ai_overview.references`, nested items, links in `markdown`. Same for AI Mode.
3. Mentions totals/comparison: LLM Mentions. Specific buyer prompts: LLM Responses with web search.
4. One row per cited URL: query/prompt, engine, URL, type, are we mentioned, draft action.
   Pitches go to `../offpage/authority.md` and need approval before contact.
5. Sort by citation frequency.

## 6. Workflow C: intent lock before a draft

Output: `seo/intent-locks/<slug>.md`. See `../architecture/query-ownership.md` section 3. Fetch the
top 5 pages with plain HTTP only to count signals (inputs, tables, heading depth, rough length).

## 7. Market rules

- Judge rankings only on the target market's SERP (location + language). A US SERP is not evidence
  for a Hebrew or Japanese site.
- Israel: DataForSEO location `2376`, SERP language `he`; Google Ads volume endpoints take Hebrew as
  `iw` (or omit `language_code`). Hebrew variants to check separately: full vs defective spelling,
  one-letter prefixes (ה ו ב ל מ ש כ), gender/plural forms, Hebrew vs transliterated/English terms,
  city modifiers.
- Japanese/Chinese: transcreate query shapes; zh-Hans vs zh-Hant are separate markets; Bing/IndexNow
  matters more there. CJK titles ~30 full-width chars.
- AI Mode is not available in every country: check Google's availability list before pulling.
