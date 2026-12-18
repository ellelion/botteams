# Next.js App Router mapping

Use when the repo is Next.js (App Router). Verified 2026-12-18. Current stable on npm: `next`
16.5.3 (checked 2026-12-18). Many repos still run 15.x: read `package.json` first and adapt.

## 1. Where each SEO concern lives

| Concern | Where |
|---|---|
| Site-wide metadata + `metadataBase` | `app/layout.tsx` `export const metadata` |
| Per-page static metadata | `export const metadata` in `page.tsx` |
| Per-entity dynamic metadata | `export async function generateMetadata({ params })` |
| Canonical | `metadata.alternates.canonical` (+ `metadataBase`). **App Router emits no canonical by default** |
| Robots meta | `metadata.robots` (e.g. `{ index: false, follow: true }`) |
| Sitemap | `app/sitemap.ts` (or `generateSitemaps()` for splits); a custom `app/sitemap.xml/route.ts` also works |
| robots.txt | `app/robots.ts` or `app/robots.txt/route.ts` |
| OG image | `opengraph-image.tsx` or `metadata.openGraph.images` |
| 404 | `notFound()` + `app/not-found.tsx` (returns a real 404) |
| Redirects | `next.config` `redirects()` with `permanent: true` (308) or middleware/proxy |
| Images | `next/image` (dimensions, `priority` on the LCP image only) |
| Fonts | `next/font` (self-hosted, no external font request) |
| JSON-LD | plain `<script type="application/ld+json">` in a server component |

Do not hard-code "file X already exists" in notes. Re-derive from the repo each time.

## 2. Render mode

- Build output legend: `○` static, `●` SSG (generateStaticParams), `◐` partial prerender (Next 15
  experimental, Next 16 with Cache Components), `ƒ` dynamic (server-rendered on demand).
- A route goes dynamic when it (or a child) uses `export const dynamic = 'force-dynamic'`, reads
  `searchParams`, `cookies()`, `headers()`, or runs an uncached fetch. In Next 15+ `fetch` is
  uncached by default; set `next: { revalidate: N }` or `cache: 'force-cache'` where content allows.
- `ƒ` still returns full HTML. It is not an "empty shell". The empty-shell failure is client-side
  data fetching. Prefer static/ISR for content routes for speed and cost, then prove content with curl
  (see `rendering.md`).
- Keep filter/sort/search as client state on catalog pages if reading `searchParams` would force
  the whole page dynamic and mint crawlable facet URLs (see `crawl-index.md` facet tree).

## 3. Patch rules

- No `'use client'` at the top of a `page.tsx` whose content should rank.
- No `useEffect` + fetch for primary content.
- `Link` / real `<a href>` for navigation; `next/image` for content images.
- Every dynamic route: `generateMetadata` + `notFound()` when data is missing.
- Omit unknown authors, ratings, prices, dates in metadata and JSON-LD; never placeholders.
- `dateModified` only when content materially changed.
- Canonical URL, OG URL, sitemap URL and robots indexability agree.
- After content/DB edits on ISR pages, trigger on-demand revalidation (`revalidatePath` /
  `revalidateTag`) or pages can serve stale content across edits.

## 4. Verify

- `next build` (or the repo script) passes; paste the legend lines you rely on.
- `curl -s` the built or deployed route: main text, H1, canonical, JSON-LD present without JS.
- Each JSON-LD block parses (`JSON.parse`).
- `curl -sI` on `/robots.txt`, `/sitemap.xml`, a 404 and a redirect.
