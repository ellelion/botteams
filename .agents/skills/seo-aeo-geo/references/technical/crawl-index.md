# Crawl and index control

Scope: robots vs noindex, X-Robots-Tag, canonicals, status codes, redirects, 404 rules, the 2 MB
fetch limit, faceted navigation, hreflang, URL rules. Verified 2026-12-18 unless a line says otherwise.
Primary sources: Google Search Central docs (URLs inline) and the changelog
https://developers.google.com/search/updates (entries through 2026-12-11).

## 1. robots.txt vs noindex (the rule people get wrong)

- robots.txt controls **crawling**, not indexing. A disallowed URL can still be indexed from links
  (URL-only result). Source: https://developers.google.com/search/docs/crawling-indexing/block-indexing
- To keep a page out of Google, use `noindex` (meta robots or `X-Robots-Tag` header) and keep the
  page **crawlable**. If robots.txt blocks it, Googlebot never sees the noindex.
- Pick ONE mechanism per URL. `Disallow` + `noindex` on the same URL is a contradiction.
- Use `Disallow` for crawl waste only: API paths, internal search results, infinite parameter spaces.
- Google reads only `user-agent`, `allow`, `disallow`, `sitemap` in robots.txt. `host:` and
  `crawl-delay` are ignored by Google (Bing and others may read `crawl-delay`).
  Source: https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- Robots group matching (RFC 9309): a crawler obeys only the most specific group that names it. If a
  `User-agent: GPTBot` group exists, GPTBot ignores the `*` group. Within a group, the longest
  matching path wins; on a tie, `Allow` wins.
- Robots meta tags must sit in `<head>`; Google documented behavior for tags outside `<head>`
  (changelog 2026-03-24, mirror). Do not rely on body placement.

## 2. Canonicals

- Every indexable page declares one absolute self-canonical. Variants point at the clean URL.
- `rel=canonical` is a strong hint, not a directive. Google can pick another URL; check the
  "Google-selected canonical" in URL Inspection.
- One protocol and one host (https; apex or www). 301 the other. One trailing-slash policy.
- Canonical, sitemap and robots must agree: a URL is either indexable (in sitemap, self-canonical,
  crawlable, no noindex) or not (out of sitemap, canonical elsewhere or noindex). No middle state.
- Do not use noindex as a canonicalization tool. Source:
  https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls

## 3. Status codes and redirects

- Removed content: 404 or 410. Moved content: 301/308 to the true replacement.
  Temporary: 302/307. Source: https://developers.google.com/crawling/docs/troubleshooting/http-status-codes
- Google follows up to 10 redirect hops but advises few ("ideally no more than 3"). House rule:
  max 1 hop to the final URL. No loops.
- Soft 404 (200 with "not found" or an empty shell) is an error. Return a real 404.
- 404 rules added 2026-11-27 (changelog):
  - Do not robots-block 404 URLs. Let Google see the 404.
  - Do not redirect every 404 to the home page (it is treated as a soft 404).
  - Remove 404 URLs from the sitemap.
  - 404s for URLs that never existed or should not exist are normal; ignore them.
- Do not return 500 or 429 to verified bots because of rate limits. Exempt verified Googlebot/Bingbot.

## 4. Googlebot 2 MB fetch limit (DETERMINISTIC check)

- Googlebot fetches only the first **2 MB of uncompressed** data per HTML, CSS or JS resource; PDF
  limit 64 MB. Content past the cut is not indexed.
  Source: https://developers.google.com/search/docs/crawling-indexing/googlebot (fetched 2026-12-18;
  clarified in changelog 2026-02-03).
- Check: `curl -s --compressed <url> | wc -c` (bytes after decompression). Over ~1.5 MB = warn,
  over 2 MB = P0 for that template. Fix: paginate, trim inline JSON/hydration payloads, move data to
  separate fetches that are not needed for the indexed text.

## 5. Faceted navigation decision tree (filters, sorts, multi-select)

Mirror: `crawling/docs/faceted-navigation.md`; live:
https://developers.google.com/crawling/docs/faceted-navigation

1. **Facet with real search demand and enough distinct content** -> a real path segment
   (`/category/red-shoes`), indexable, self-canonical, unique title/H1, in sitemap.
2. **Single-facet variant that duplicates a path page** -> canonical to the clean path page, out of
   the sitemap.
3. **Deep combos, sorts, multi-select** -> best: no crawlable link (keep as client state). If such
   URLs exist (shared links), choose ONE:
   - robots.txt `Disallow` the parameter space (Google's preferred default for facet traps), or
   - keep crawlable with `noindex, follow` (follow keeps the catalog reachable).
   Never both. Canonical/nofollow on facet links are "less effective long term" per Google.
4. Gate every programmatic page (house heuristic, not a Google number): publish only with at least
   3, ideally 5, distinct items and a unique answer. Below that, keep it a section or filter.
   Mass thin filter pages match Google's scaled content abuse policy.

## 6. hreflang and international

- Use hreflang only for real language/region alternates: bidirectional return links + `x-default`.
- Google detects language from visible content, not from `lang` or hreflang. Keep one language per
  page. Source: https://developers.google.com/search/docs/specialty/international/localized-versions
- Localize by rendering the same templates with a message catalog. Never build thin parallel pages.
- `<html lang>` is still required for browsers, screen readers, Bing and correct CJK glyphs.

## 7. URL rules

Source: https://developers.google.com/search/docs/crawling-indexing/url-structure (updated 2026-10-23)
- Hyphens, not underscores, between words.
- Google treats URL paths as case-sensitive. Normalize to lowercase and 301 other cases.
- Do not put content-changing state in `#fragments`; Google ignores fragments.
- Drop no-op parameters (session IDs, tracking) from internal links and canonicals.
- Slugs are contracts: a rename needs a 301 from the old slug. Never reuse a slug for other content.

## 8. Headers and server checks

- `X-Robots-Tag` not set to noindex by accident (common on staging configs copied to prod).
- Correct `Content-Type`; Brotli/gzip; HTTPS + HSTS; http -> https 301.
- WAF/CDN rules do not challenge Googlebot, Bingbot or wanted AI search bots
  (see `../geo/crawlers-and-controls.md`).
- `nosnippet` / `max-snippet` also limit AI Overviews and AI Mode input. A stray `max-snippet:0`
  removes the site from AI answers. Source: https://developers.google.com/search/docs/fundamentals/gen-ai-controls

## Verify

- `curl -sI <url>` -> status, `x-robots-tag`, `location` chain.
- `curl -s <url> | grep -i 'rel="canonical"'` -> one absolute self-canonical.
- Garbage URL (`/zzz-not-real`) returns 404, not 200.
- GSC URL Inspection (OpenPanel `gsc_get_page_details` or `scripts/gsc.py inspect`) -> indexed state
  and Google-selected canonical.
