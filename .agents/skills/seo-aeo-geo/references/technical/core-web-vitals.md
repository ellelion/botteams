# Core Web Vitals

Verified 2026-12-18. Source: https://developers.google.com/search/docs/appearance/core-web-vitals
and https://web.dev/articles/vitals. Do this after rendering, canonicals, sitemap and schema are
correct: a fast page that is not indexed wins nothing.

## 1. Thresholds ("good", 75th percentile of field page loads, mobile and desktop separately)

| Metric | Good | Poor |
|---|---|---|
| LCP (Largest Contentful Paint) | <= 2.5 s | > 4.0 s |
| INP (Interaction to Next Paint) | <= 200 ms | > 500 ms |
| CLS (Cumulative Layout Shift) | <= 0.1 | > 0.25 |

Claims that Google "tightened LCP to 2.0 s" are false; Google docs still say 2.5 s (2026-12-18).
CWV are part of page experience; relevance dominates. Do not sell CWV as a ranking jump.

## 2. Levers

**LCP**
- Fast server response: cache/CDN, static or ISR HTML.
- The LCP image is not lazy-loaded; give it high fetch priority (`fetchpriority="high"` or the
  framework's priority flag). Only one priority image per page.
- Modern formats (AVIF/WebP), correct `sizes`/`srcset`, explicit width and height.
- Self-host fonts (no render-blocking third-party font CSS); `font-display: swap` or optional.

**INP**
- Ship less client JS: server components by default, interactive leaves only.
- Third-party tags load after interaction readiness (afterInteractive / lazy).
- Debounce heavy input handlers; avoid large synchronous re-renders; break long tasks.

**CLS**
- Reserve space for images, embeds, ads and async blocks.
- No banners injected above content after load without reserved height.
- Matched fallback font metrics (`size-adjust`) to avoid swap shifts.

## 3. Lab vs field

| Data | Tool | Use |
|---|---|---|
| Field (real users, 28-day p75) | CrUX API `https://chromeuxreport.googleapis.com/v1/records:queryRecord`, PageSpeed Insights field section, Search Console CWV report | The truth for ranking/page experience |
| Lab (one synthetic load) | Lighthouse (Chrome DevTools / chrome-devtools MCP), PSI lab section | Diagnosis only |

- Low-traffic sites often have no CrUX data. Say "no field data", do not substitute lab numbers.
- Measure production builds, never dev mode.
- If you did not measure, write "not measured". Never estimate CWV numbers.
- Report the targeted metric before/after with tool + date, not only an overall score.
