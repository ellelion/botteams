# Mode B: repo audit

## Walk

1. Load: `../technical/crawl-index.md`, `../technical/rendering.md`, `../technical/structured-data.md`,
   `../architecture/site-graph-templates.md`; plus `../technical/nextjs.md` for Next.js,
   `../aso.md` only if app-store surfaces exist, `../geo/crawlers-and-controls.md` if AI access matters.
2. Load the site overlay if present (`.agents/skills/<site>-seo/`, `.claude/seo/`) for bindings and
   ship gates. Use the project's own SEO system instead of duplicating it.
3. Inventory routes: public vs internal. Internal routes get exactly one check: kept out of the
   index (auth, noindex, or robots for crawl waste)? Do not demand SEO polish for them.
4. Walk public surfaces in this order:
   1. Head/layout: `lang`, `metadataBase`, canonical, OG, viewport.
   2. Rendering per template: content in server HTML? client-only fetches? page weight?
   3. robots / sitemap / canonicals agree; facet handling.
   4. Status codes: real 404s (`notFound()`), redirects 301/308, no soft 404s.
   5. Content and semantics: one H1, landmarks, alt text, descriptive anchors, internal links,
      orphans, click depth.
   6. Structured data: types, real data only, required props, no placeholder ratings.
   7. Performance signals: image sizing, LCP image priority, fonts, client bundle size.
   8. AI access: robots rules for search-index bots; CDN/WAF config files if in repo.
5. If a live site exists, reconcile code vs live before calling anything "missing" (a CDN or config
   can add what code lacks, and the reverse).
6. If a build is possible, run it and read the route legend; curl the built output.

## Output format

Prioritized findings:
- **P0** blocks indexing or rendering (noindex leak, robots block, client-only content, soft 404s,
  >2 MB pages, broken canonicals).
- **P1** costs rankings or citations (missing metadata, duplicate titles, no sitemap, facet bloat,
  missing internal links, fabricated or invalid schema).
- **P2** polish.

Each finding: where (`file:line`) · what · why it matters · exact fix · how to verify · label.
End with: checks not run (and why), owner questions, and a short fix order.
