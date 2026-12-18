# Rendering: is the content in the HTML?

The highest-leverage technical check. Verified 2026-12-18.

## 1. Facts

- Googlebot renders JavaScript, but rendering is queued and can lag. Google: content in the initial
  HTML response is the safe path; "not all bots can run JavaScript".
  Source: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- Most AI crawlers do not execute JavaScript (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot were
  observed fetching raw HTML; Vercel/MERJ log study, Dec 2024, secondary). The vendors do not
  document rendering. Label: ESTIMATE, strong. Treat raw HTML as what AI retrieval sees.
- Google's AI features use the Search index, so for Google AI Overviews/AI Mode the normal Googlebot
  rules apply.

## 2. The test (DETERMINISTIC)

```bash
curl -sL --compressed -A "Mozilla/5.0 (compatible; Googlebot/2.1)" https://example.com/page \
  | grep -c "a phrase from the main content"
```
Pick 2-3 phrases a user sees in the browser. If they are absent from the raw HTML, AI engines
cannot quote them and Google depends on deferred rendering. Also check title, canonical, JSON-LD
and internal `<a href>` links in the raw HTML.

## 3. Render modes - correct framing

| Mode | Crawler sees full content? | Notes |
|---|---|---|
| Static / SSG | Yes | Best TTFB and resilience |
| ISR / revalidate | Yes | Static speed + freshness |
| Server-rendered on demand (Next.js `ƒ` Dynamic) | **Yes, if the server HTML is complete** | Slower TTFB, more cost; not invisible |
| Partial prerender (static shell + streamed holes) | Shell yes; streamed parts yes if streamed in the same response | Verify with curl |
| Client-side fetch (`useEffect` -> API -> render) | **No** (empty shell for non-rendering bots) | This is the real failure |

Rule: "prove the content is in the served HTML". Prefer static/ISR for speed and cost. A dynamic
route is acceptable when its HTML is complete. Do not tell anyone "`ƒ` routes are invisible".

## 4. Patterns

- Server components (or server templates) for content. Push interactivity into leaf components.
- Hydration is fine; content that exists only after hydration is not.
- Links must be real `<a href>` in server HTML, not `onClick` navigation.
- Content injected by third-party widgets, personalization or analytics is not reliable for indexing.
- Infinite scroll as the only path: add real paginated URLs or crawlable "load more" links.

## 5. Hidden-content rules

- Content in accordions or tabs that IS in the served DOM is indexed by Google (mobile-first
  indexing docs). Content that enters the DOM only on click, hover or modal open is not.
- AI extractors favor what is visible and early in source. Keep the primary answer and the main
  table expanded and in the default tab. Collapse only secondary detail.
- Source order: put H1 + answer early in the HTML, even if CSS places a sidebar first. Do not push
  the main content thousands of bytes down behind mega-menus and filter dumps.
- Carousels: only the first slide is reliably seen. Use a static grid for key items.

## 6. Interstitials and hijacks

- Intrusive interstitials over content on load (mostly mobile) hurt page experience.
- Back-button hijacking is a spam policy violation (changelog 2026-04-13; FAQ 2026-11-23).
- Consent banners: dismissible, do not cover the main content.

## Verify

- curl test above for each template type, pasted into the report as evidence.
- Built route list / build legend for the templates you rely on (framework specific: `nextjs.md`).
- No important block reachable only through a tab, accordion, modal or JS fetch.
