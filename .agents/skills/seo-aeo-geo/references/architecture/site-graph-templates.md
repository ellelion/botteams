# Site graph, templates, internal linking, layout anti-patterns

Generic. Adapt node names to the site; read the live routes and data model first, never memory.
A data enum is not a public surface: never infer a route from a database value.

## 1. Page graph (tiers)

```
/                      Tier 0  home: entry to the catalog/product (one H1, a hub, not a splash)
├─ /<category>         Tier 1  hubs: the canonical spine; static/ISR; in sitemap
├─ /best/<x>-for-<y>   Tier 2  comparison / "best X for Y": selective, never bulk-spun
├─ /<category>/<item>  Tier 3  entity pages: the atomic unit everything links to
├─ /guides, /research  Tier 2  editorial + original data (linkable assets)
└─ /about, /pricing, /faq, /contact   Tier 4  trust + conversion
   machine endpoints: /robots.txt, /sitemap.xml, optional /llms.txt
```

Rules:
1. One canonical axis per concept. Each entity has exactly one home URL; other pages cross-link it.
2. Hubs are indexable; filtered views are non-canonical (see `../technical/crawl-index.md` facet tree).
3. No orphans: each entity is linked from its hub + at least one cross-cut page, in server HTML.
4. Breadcrumbs on every non-home page (Home > Category > Item), built from the live hierarchy.
5. Click depth: money pages within 3 clicks of home.
6. Gate programmatic pages (house heuristic): at least 3, ideally 5 real items and a unique answer.
   Promote a filter to a URL only with both inventory and real query demand.
7. Paid or partner placements: labeled, outside editorial rankings and citable answer blocks; paid
   links carry `rel="sponsored"`.

## 2. Universal template rules

- One H1 = the page's intent. H2/H3 can be question-shaped when users ask questions.
- Answer first: the first content block after breadcrumb/H1 answers the page's question,
  self-contained, server-rendered, early in source. No fixed word count is a Google rule (Google:
  "no ideal page length"); 40-80 words is a house default for an opening answer.
- Visible "Updated <date>" only when content really changed.
- Filters, switchers and tabs enhance a complete server page; never the only path to content.

## 3. Templates (source order)

**Hub** - breadcrumb; H1 + one-sentence definition; scope + freshness line with real counts;
crawlable jump links; client-side filters that do not mint indexable URLs; items grouped by use case
(H2 per group, item links with descriptive anchors); cross-links to sibling hubs; related comparison
pages; optional visible FAQ; footer.

**Entity / detail** - breadcrumb; H1 = entity name; one-sentence verdict ("X is a <type> for <who>
that <does what>"); trust strip with real facts (updated date, license, maker, price); primary CTA;
spec table; what it does (first paragraph self-contained); how to start; editorial take with method
link; 3-5 alternatives with one-line verdicts; labeled sponsored slot if any; footer.

**Comparison / "best X for Y"** - breadcrumb; H1 = the exact query; answer block naming the top
2-3 picks with the reason; comparison table (static HTML, same criteria for all, real weaknesses
column); method line + visible date; ranked rundown (H2 per pick, independently quotable); how to
choose; sponsored slot outside the ranked list; related comparisons + parent hub.

**X vs Y** - same criteria table, real prices, the other product wins some rows, verdict per buyer
type. A page your product sweeps is an ad, not a comparison.

**Home** - one H1 stating what the site is (self-contained, reusable definition); category spine
links; featured/freshest; trust line; footer. Catalog reachable in server HTML.

## 4. Internal linking

- Anchors name the destination ("<name> <type>"), never "click here" or a bare number.
- Keep statistics in the sentence, not in the anchor.
- Related-item blocks rendered server-side give every entity inbound links.
- Orphan sweep: crawl the built site from home following `<a href>`, diff the reachable set against
  sitemap URLs; report the count found.
- Sitewide links to sister domains you own: `rel="nofollow"` (house rule; sitewide reciprocal
  dofollow between same-owner domains is a link-network pattern). Editorial dofollow on one page
  (e.g. /about) is fine.

## 5. Layout anti-patterns

| Trap | Fix |
|---|---|
| Answer or catalog inside collapsed accordion / non-default tab | Expand by default; collapse only secondary detail |
| Carousel for key items | Static grid/list |
| Core content in modal, hover or click-to-fetch | Never; in server DOM |
| Visual order != source order, H1 buried after nav/filter dump | Put H1 + answer early in source; position sidebars with CSS |
| Client-only data fetch for primary content | Server render |
| `onClick` navigation | Real `<a href>` |
| Infinite scroll only | Paginated URLs or crawlable load-more |
| Lazy-loaded hero image; no reserved dimensions | Eager hero; width/height on all media |
| Heavy client component high in the tree | Small interactive leaves |
| Full-screen interstitial on load; back-button hijacking | Delay/limit; never hijack (spam policy) |
| Sponsor reorders an editorial ranking | Labeled slot outside the ranking |
| Personalized core content | Core content identical for all; personalize side modules |

## 6. Verify

- `curl -s <route>`: answer block, table, item links present early, without JS.
- One H1; no content reachable only via tab/accordion/modal/JS.
- Orphan count and max click depth from a real crawl.
- No facet URL in the sitemap or self-canonical.
