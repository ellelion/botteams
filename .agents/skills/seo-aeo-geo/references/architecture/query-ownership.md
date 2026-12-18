# Query ownership: one intent = one canonical URL

The central invariant for SEO and GEO. Verified 2026-12-18.

## 1. Why

- Google's ranking systems include deduplication (near-identical pages: one shown), canonicalization
  (one representative URL per duplicate cluster) and site diversity ("generally" no more than two
  listings from one site in top results). Source:
  https://developers.google.com/search/docs/appearance/ranking-systems-guide
- A 3rd or 4th same-intent page adds no SERP slots. It splits clicks, internal links and links.
- Bing (blog, Dec 2025, "Does Duplicate Content Hurt SEO and AI Search Visibility?"): LLM-based
  answers cluster near-duplicate URLs and pick one. Source:
  https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility
- Google AI-optimization guide: extra pages made for fan-out query variants to manipulate results
  violate the scaled content abuse policy. Source:
  https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## 2. Pre-write branch (run before any new page)

1. **Search the site** for an existing owner: route list, sitemap, `site:` check, GSC pages for the
   query (OpenPanel `gsc_get_query_details` / `gsc_get_cannibalization`).
2. Pick ONE outcome:
   - **NEW page** - no owner, real demand, SERP fit, enough unique substance, internal links planned.
   - **UPDATE** the existing owner (most common right answer).
   - **ADD internal links** to the owner from related pages.
   - **BRIEF a third party** (reviewer, partner, directory) with facts, screenshots, current pricing,
     real limits, when the winning SERP results are off-site.
   - **Publish NOTHING.** A useful SEO agent knows when not to publish.
3. Write the decision and evidence in the task output.

## 3. Intent lock (no draft, no new indexable route without it)

Use the live SERP for the target market (DataForSEO, see `../data/keywords-serp.md` Workflow C):
1. Read the top 5 organic results and the SERP features (AI Overview, People Also Ask, video,
   local pack, shopping).
2. Lock the format from the majority of the top 5: tool, listicle, docs, landing, comparison,
   product, video/experience, or a mix that copies positions 1-3.
3. Lock file states: query, market (location + language), date, format, evidence, must include,
   must not include, features to try to earn. The shipped page must match the lock.
4. Never lock intent on a SERP flagged as poisoned/unresolved.

## 4. Cannibalization: diagnose, then fix

Overlap is not cannibalization. Different intents sharing words (hub vs detail vs how-to) is
healthy. Diagnose intent first; never merge a money page into an informational one.

Signals: two URLs swapping for one query in GSC; both with impressions and neither stable;
same H1/title intent; same opening answer.

Fix tree:
1. **Consolidate** - same intent: merge into the stronger URL + 301 the weaker; update internal
   links and sitemap.
2. **Differentiate** - legitimate pages overlap: retarget titles/H1/content to distinct queries
   (hub = broad term; detail = entity + use case).
3. **Canonicalize** - structural variants only (filters, params, print views), not editorial overlap.
4. **Noindex** - thin utility permutations that must exist for users.

Recovery time after a fix: no reliable public number. Re-measure at +14 and +28 days (GSC), label
the result MEASURED with dates, and note core updates in the window.

## 5. Keyword map (prevention)

- Every indexable URL has one primary intent + a few supporting terms. No duplicates across URLs.
- Hub-and-spoke: hubs own broad terms, spokes own narrow ones, each links the other.
- On template sites, give each template its own query shape (hub vs "best X for Y" vs guide vs
  detail) so they do not all chase "best <thing>".
- One canonical pricing page (plans, limits, add-ons, billing terms, worked total-cost examples).
  Do not split pricing / cost / fees into separate pages.
- Store the map in the repo (e.g. `seo/content-map.md`) and update it with each new page.
