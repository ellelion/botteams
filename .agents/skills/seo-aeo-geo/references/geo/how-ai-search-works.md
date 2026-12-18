# How AI search retrieves and cites (read first for any GEO task)

Verified 2026-12-18. Labels: DOC = vendor primary doc; MEASURED-EXT = third-party measurement
(dated, re-verify before quoting); UNVERIFIED = no primary source.

## 1. Google's own position: GEO is still SEO (DOC)

Source: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (added
2026-05-15; absorbed the old "AI features" page on 2026-12-02).
- Eligibility for AI Overviews / AI Mode: the page "must be indexed and eligible to be shown in
  Google Search with a snippet", and the site "must be included in Search generative AI features in
  Search Console". No other technical requirement.
- "You don't need to create new machine readable files, AI text files, markup, or Markdown";
  Google Search ignores them (this covers llms.txt).
- "No special schema.org markup you need to add."
- "There's no requirement to break your content into tiny pieces"; "no ideal page length".
- Query fan-out: the model issues "a set of concurrent, related queries". Making extra pages per
  variant to manipulate results "violates Google's scaled content abuse spam policy".
- "Seeking inauthentic 'mentions' across the web isn't as helpful as it might seem."
- Merchant Center and Business Profile data help products/services show in AI responses. The guide
  also points to agent-friendly site practices (web.dev) and the Universal Commerce Protocol (ucp.dev).
- Spam policies apply to generative AI responses in Search (changelog 2026-05-15).

So for Google: indexability + snippet eligibility + the Search Console control + helpful,
non-commodity content. Everything sold as "special AEO" for Google is SEO or speculation.

## 2. Trained memory vs live retrieval

- **Trained memory**: what the model already knows; lags months; usually a bare **named** mention.
- **Live retrieval**: the system fetches pages at answer time; this produces a clickable **citation**.
- Presence ladder per response: **cited** (your URL is a source) > **named** (brand in prose, no
  link) > **considered** (in the retrieval pool only; rarely observable) > **missing**.
  Never collapse named into cited; the fixes differ (authority/off-site vs retrieval/page).

## 3. Per-engine retrieval (no unified AI index)

| Surface | Retrieval source | Label |
|---|---|---|
| Google AI Overviews, AI Mode | Google Search index + fan-out; Googlebot | DOC |
| Gemini app | Google systems; grounding outside Search governed by Google-Extended; not in the GSC gen-AI report | DOC (Google-Extended doc) |
| ChatGPT search | OAI-SearchBot index; OpenAI says it "sometimes partners with other search providers" (unnamed) | DOC (help.openai.com/en/articles/9237897). "Bing" is UNVERIFIED |
| Microsoft Copilot | Bing index | DOC (Bing Webmaster AI Performance covers Copilot) |
| Claude | Brave Search (confirmed 2025, TechCrunch 2025-03-21) + Anthropic's own Claude-SearchBot index; current mix not published | DOC for Claude-SearchBot; mix UNVERIFIED |
| Perplexity | Own index (PerplexityBot) + live fetch (Perplexity-User) | DOC |

Being indexed is necessary, not sufficient, for a citation.

## 4. Google surfaces are measured separately

AI Overviews and AI Mode appear in the Search Console generative AI report; the Gemini app and
Search Labs experiments do not (support.google.com/webmasters/answer/16984139). Measure each
surface separately; do not roll them into one "Google" number. Whether they cite different sources
for the same query: observed in third-party samples, UNVERIFIED as a rule.

## 5. Ranking is not citation (MEASURED-EXT)

Ahrefs (2026-03-02, 863K SERPs, 4M AI Overview URLs): 37.9% of AI Overview cited URLs were also in
the top 10 organic results; July 2025 figure about 76%. Ahrefs changed its parsing method, so treat
the drop as directional. Source: https://ahrefs.com/blog/ai-overview-citations-top-10/
Implication: top rankings help but do not guarantee citation; sub-question fit matters.

## 6. Engines barely overlap

Different engines cite different sources for the same prompt (direction consistent across
third-party studies; no stable primary number). Report per engine. A single global "GEO score"
misleads.

## 7. What changes which page is cited (honesty line)

Where citations go is observable; why one page was chosen is not settled. The only controlled
study (Princeton GEO, arXiv 2311.09735, KDD 2024) ran on a simulated GPT-3.5 engine over top-5
Google results in 2023 (Perplexity was a secondary test). Its strongest levers were adding
quotations, statistics and cited sources (best case about +40% visibility); keyword stuffing did
not help. Not re-tested on 2026 engines. Use it as direction, not proof.

## 8. Commerce and agents

- Product feeds (Merchant Center) + Product/Offer markup + real reviews feed AI shopping surfaces.
- Aggregator/supplier units can appear in AI Mode and AI Overviews (changelog 2026-12-04).
- OpenAI runs OAI-AdsBot to check ChatGPT ad landing pages (developers.openai.com/api/docs/bots).

## 9. Audit implications

- Assess and report per engine. Separate named from cited.
- Access first (crawlers + Search Console control), then citable content, then off-site evidence.
- On-page work changes WHICH page is cited; off-site evidence changes WHETHER the brand appears.
- Licensing deals with large publishers shape some source pools; a normal brand cannot optimize into
  them. Focus on sources it can earn (reviews, comparisons, roundups, forums, docs).
