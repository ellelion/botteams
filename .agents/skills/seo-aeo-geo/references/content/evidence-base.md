# Evidence base: the only place numbers live

Rule: quote a GEO/SEO number only from this table (with its date) or from a live tool call you name.
Confidence: HIGH = vendor primary doc; MED = reputable third-party measurement, method disclosed;
LOW = single study / anecdote; UNVERIFIED = no primary source found. Re-verify by the date given.
Table verified 2026-12-18.

## Google / Bing / platform facts

| Claim | Source | Date | Conf. | Re-verify by |
|---|---|---|---|---|
| CWV good: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1 | developers.google.com/search/docs/appearance/core-web-vitals | fetched 2026-12-18 | HIGH | 2027-03-18 |
| Googlebot indexes first 2 MB uncompressed per HTML/CSS/JS file; PDF 64 MB | developers.google.com/search/docs/crawling-indexing/googlebot | fetched 2026-12-18 (changelog 2026-02-03) | HIGH | 2027-03-18 |
| AI Overviews/AI Mode need: indexed + snippet-eligible + site included in Search Console gen-AI control | developers.google.com/search/docs/fundamentals/ai-optimization-guide | fetched 2026-12-18 | HIGH | 2027-03-18 |
| GSC gen-AI performance report: launched 2026-06-03 (impressions, subset of sites); all sites worldwide 2026-08-31; clicks/CTR + AI query groups + impression share added 2026-12-01 | developers.google.com/search/blog/2026/06/gen-ai-performance-reports; support.google.com/webmasters/answer/16984139; changelog 2026-12-01 | 2026-06-03 / 08-31 / 12-01 | HIGH (Dec 1 feature list: MED, partly secondary) | 2027-03-18 |
| Search Analytics API `scope: "generativeAi"` (AI Overviews, AI Mode, Discover gen-AI); data from 2026-05-18; no position returned; announced 2026-12-09 | developers.google.com/webmaster-tools/v1/searchanalytics/query; date + "no query dimension" from secondary (seroundtable, ppc.land) | 2026-12-09 | HIGH (field) / MED (date, query limit) | 2027-03-18 |
| GSC gen-AI report excludes Gemini app and Search Labs | support.google.com/webmasters/answer/16984139 | fetched 2026-12-18 | HIGH | 2027-03-18 |
| FAQ rich result stopped 2026-05-07; docs removed 2026-06-15 | developers.google.com/search/updates | 2026-05-08 / 06-15 | HIGH | - |
| `__usage_ai-training` supported by Google "in early 2027" | developers.google.com/search/docs/fundamentals/gen-ai-controls | fetched 2026-12-18 | HIGH | 2027-03-18 |
| Anthropic recognizes a no-training signal since 2026-10-30 | support.claude.com/en/articles/8896518 | page dated 2026-11-04 | HIGH | 2027-03-18 |
| IndexNow participants: Bing, Yandex, Seznam, Naver, Yep, Internet Archive, Amazonbot (not Google) | indexnow.org/searchengines.json | fetched 2026-12-18 | HIGH | 2027-03-18 |
| Bing AI Performance (Copilot + Bing AI citations, grounding queries) public preview | blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview | 2026-02-10 | HIGH | - |
| Bing AI Performance adds Intents, Topics, Citation Share, Compare | blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare | June 2026 | MED (read via coverage) | 2027-03-18 |
| GA4 "AI Assistant" default channel (medium `ai-assistant`) | Secondary (SEJ, martech.org); Google help table not yet updated | May 2026 | MED | 2027-03-18 |
| Site diversity: generally max two results from one site in top results | developers.google.com/search/docs/appearance/ranking-systems-guide | mirror 2026-07-06 | HIGH | 2027-03-18 |

## GEO measurements (third party)

| Claim | Source | Date | Conf. | Re-verify by |
|---|---|---|---|---|
| 37.9% of AI Overview cited URLs were in the top 10 (was ~76% in July 2025; method changed) | ahrefs.com/blog/ai-overview-citations-top-10/ | 2026-03-02 | MED | 2027-03-02 |
| 18.2% of AIO-cited pages not ranking in top 100 were YouTube URLs | same | 2026-03-02 | MED | 2027-03-02 |
| Princeton GEO: quotations, statistics, cited sources were the strongest levers; best case about +40% visibility; keyword stuffing did not help. Simulated GPT-3.5 engine over top-5 Google results; Perplexity secondary | arxiv.org/abs/2311.09735 (KDD 2024) | 2023 | MED (one study, old engine) | - |
| Princeton: "+115%" for Cite Sources applied to sites ranked 5th in the SERP (top-ranked site lost ~30%). It is SERP position, NOT "low-authority domains" | arxiv.org/abs/2311.09735 | 2023 | MED | - |
| Reddit share in ChatGPT citations fell after mid-2025; "Reddit is the #1 / 40% source" is outdated | semrush.com/blog/reddits-citations-in-chatgpt-fall/ | 2025 | MED | 2027-03-18 |

## Do NOT use (wrong, outdated or unsourced)

| Claim | Why |
|---|---|
| "Reddit is 40% of LLM citations" / "single most-cited source" | June 2025 citation frequency misread as share; since declined |
| Princeton "+40% cite / +37% stats / +30% quotes / +25% authoritative" table | Numbers mis-mapped; use the ranked direction above |
| "Low-authority domains gain up to +115%" | Wrong: it was SERP position 5 |
| "Princeton measured on Perplexity" | Wrong: main runs on a simulated GPT-3.5 engine |
| "Highly Cited badge" on AI Overview links | No Google doc; was a 2022 Top Stories label |
| "~30% of AIO domains are not on page one" | Outdated; see Ahrefs 2026 |
| "~127,000 citations, 70% cited by one engine" | No source named |
| "~40% of outside sources are competitors" | No source named |
| "Fresh content gets 3.2x more AI citations" | Vendor compilation, no method |
| "AI referrals convert N x better" | Single vendor compilation |
| "40-60 words is the AI answer length" / "134-167-word passages" | Heuristics; Google: no chunking, no ideal length |
| "~4-6 weeks rankings / 6-10 weeks AI citations to settle" | No source |
| "Unlinked mentions are an entity ranking signal" | No Google statement; Google says inauthentic mentions do not help |
| "Most subreddits enforce a 9:1 rule" | Not a sitewide Reddit rule; read each subreddit's rules |
| "Engines prefer disclosed-independent sources" | No source; keep disclosures for trust, not ranking |
| "GSC cannot show AI impressions" | Outdated since 2026-06-03 / 08-31 |
| "Google LCP threshold is 2.0 s" | False |
| "1.74% of new pages reach top 10 in a year" | Specific post not verified in this pass |
| Google Play long-description "2-3% keyword density" | Unsourced; keyword stuffing risk |
