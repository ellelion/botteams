# Structured data (JSON-LD)

Verified 2026-12-18 against https://developers.google.com/search/docs/appearance/structured-data/search-gallery
and the Search Central changelog. Re-check the gallery before promising any rich result.

## 1. Iron rules

- JSON-LD mirrors **visible, true** page content. No hidden-only claims.
- Never invent `aggregateRating`, `review`, awards, counts, prices, authors or dates. If no real
  source field exists, omit the property. Placeholders never go into JSON-LD.
- Votes, likes or install counts are not ratings. Do not map them to `AggregateRating`.
- Fake or undisclosed incentivized reviews in review markup break the review snippet guidelines
  (changelog 2026-07-24). Self-serving reviews of your own LocalBusiness/Organization are not eligible.
- Structured data is not required for Google AI features: "there's no special schema.org markup you
  need to add" (https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
  Treat schema as rich-result eligibility + entity disambiguation, not a citation lever.

## 2. Rich results Google lists today (gallery, fetched 2026-12-18)

Article, Breadcrumb, Carousel, Course list, Dataset, Discussion forum, Education Q&A, Employer
aggregate rating, Event, Image metadata, Job posting, Local business, Math solver, Movie,
Organization, Product (incl. merchant listings), Profile page, Q&A, Recipe, Review snippet,
Software app, Speakable, Subscription and paywalled content, Vacation rental, Video.

## 3. Removed or no longer shown (dated)

| Feature | Status | Date / source |
|---|---|---|
| FAQ (`FAQPage`) | Rich result stopped showing; docs removed | Stopped 2026-05-07; docs removed 2026-06-15 (changelog) |
| HowTo | Rich result removed | 2023 (changelog) |
| Sitelinks search box (`WebSite` + `SearchAction`) | Removed | Nov 2024 (changelog) |
| Practice problem | Docs removed | 2026-01-06 (changelog, per technical audit) |
| Book actions (partly), Course info, ClaimReview, Estimated salary, Learning video, Special announcement, Vehicle listing | Simplified away | June 2025 batch (changelog, mirror) |
| Breadcrumbs on mobile results | Desktop-only display | Jan 2025 (changelog, mirror) |

Valid markup for a removed feature is harmless but earns nothing in Google. Do not sell it as a win.
A visible FAQ section is fine when readers need it; `FAQPage` markup is optional hygiene.

## 4. Per-type requirements that trip people

- **Software app** (https://developers.google.com/search/docs/appearance/structured-data/software-app):
  required `name`, `offers.price` (0 if free), and **one of `aggregateRating` or `review`**.
  Recommended `applicationCategory`, `operatingSystem`, `offers.priceCurrency` if price > 0.
  No real rating or review = no rich result. Ship `SoftwareApplication` for entity clarity anyway;
  never add a rating to "fix" eligibility.
- **Product / merchant listing**: real price, availability, shipping/returns where shown. Merchant
  Center feeds also feed AI shopping surfaces (see `../geo/how-ai-search-works.md`).
- **Local business**: `name` + `address` required; use the most specific subtype. NAP identical to
  the Business Profile. A service-area business with a hidden address does not publish a street
  address in schema either (house rule).
- **Organization**: `name`, `url`, `logo`, `sameAs` only to profiles that exist and return 200.
- **Article**: `headline`, `author` (real person or the organization), `datePublished`,
  `dateModified` only when the content materially changed.
- **ItemList**: a carousel rich result only for specific supported types (gallery "Carousel").
  Elsewhere it is machine-readable hygiene, not a proven AI-citation lever.
- **BreadcrumbList**: absolute URLs, 1-indexed positions, built from the live hierarchy (never from a
  retired taxonomy or a redirecting URL).

## 5. Injection

- Server-render JSON-LD in the initial HTML: `<script type="application/ld+json">`. In React/Next.js
  render a plain `<script>` with `JSON.stringify`; do not route it through a deferred script loader.
- Build objects in a helper module, not inline in route files. Escape `<` in strings to prevent
  `</script>` injection.

## 6. Validate

- Google Rich Results Test (https://search.google.com/test/rich-results) for eligibility.
- Schema Markup Validator (https://validator.schema.org/) for syntax.
- `curl -s <url> | grep -c 'application/ld+json'` -> present in raw HTML.
- Every rating/count/price traces to a real data field. If you cannot name the field, remove it.
- Search Console enhancement reports after deploy.
