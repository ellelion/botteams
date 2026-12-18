# Citable content (SEO + AEO + GEO)

Rules for public pages that should rank and be cited. Prose craft (voice, slop removal) belongs to
`write-content` / `human-voice`; this file owns the search rules. Verified 2026-12-18.
Every number you put on a page needs a source and a date (see `evidence-base.md` for GEO numbers).

## 1. Google's baseline (DOC)

Google's AI-optimization guide and helpful-content docs:
- Make non-commodity content: first-hand experience, original data, expert view. Generic
  information is cheap to produce and no longer differentiates.
- Keep facts accurate and current. AI-assisted content is judged like any content; check its
  accuracy before publishing (Google's generative AI content guidance, last updated 2026-10-01).
- No ideal length; no need to chunk content for AI.
- Good page experience; semantic HTML; images and video where they help (AI features show them).
- Reduce duplicate pages (see `../architecture/query-ownership.md`).
Sources: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide,
https://developers.google.com/search/docs/fundamentals/creating-helpful-content,
https://developers.google.com/search/docs/fundamentals/using-gen-ai-content

## 2. Page rules

- **Answer first.** Open each page (and each major section) with a direct, self-contained answer to
  its question, then the detail. House default 40-80 words for the opening answer; this is a
  heuristic, not a Google rule.
- **Self-contained claims.** Name the subject explicitly (not "it"); one claim per sentence; the
  sentence must make sense when quoted alone.
- **Definition line** on entity pages: "<Name> is a <category> for <audience> that <does what>."
  Reuse one canonical definition string across the site, schema `description` and profiles.
- **Specifics over adjectives.** Exact figures with source and date ("as of 2026-12-18"). Cut
  marketing words that carry no fact.
- **Inline sources.** Link primary sources for factual claims. In the Princeton GEO study, adding
  quotations, statistics and cited sources gave the largest gains (direction, 2023, simulated engine;
  see `evidence-base.md`).
- **Comparisons:** same criteria for every option, real prices, a real weaknesses/limits column,
  verdict per buyer type. A comparison your product sweeps is an ad.
- **Tables and lists** for specs and comparisons, in static HTML.
- **Question headings** where users phrase questions; label headings elsewhere are fine.
- **Visible dates.** "Updated <date>" only when content changed. Never a fake fresh date.
- **Authorship / provenance.** Real author with real credentials where expertise matters, or the
  organization as author. Method page for any ranking or score. No invented reviewers or awards.
- **YMYL topics** (health, money, safety, legal): no outcome promises; show who is responsible and
  their real experience; Trust is the most important part of E-E-A-T (Search Quality Rater
  Guidelines, edition 2025-09-11).
- **Visible FAQ** only when readers need it. FAQPage markup gives no Google rich result since
  2026-05-07.
- **Video:** if the best evidence is video, add a transcript, chapters, VideoObject markup and an
  on-page embed tied to the text.
- **Entity clarity:** consistent name, category and audience across the site and third-party
  profiles. If AI describes the brand wrong, find the cause: missing facts, buried facts (PDFs,
  gated decks, JS-only), or stale third-party sources; fix in that order.

## 3. Things that are spam or useless

| Tactic | Status | Source |
|---|---|---|
| One page per fan-out query variant | Scaled content abuse | AI-optimization guide |
| Mass AI-generated pages with no added value | Scaled content abuse | spam policies |
| Manipulating generative AI responses | Spam policies apply to AI responses (2026-05-15) | changelog |
| Doorway pages (city/keyword swaps) | Doorway abuse | spam policies |
| Hosting third-party content to exploit your site's signals | Site reputation abuse (EEA enforcement change 2026-08-28) | spam policies |
| Hidden text, keyword stuffing | Spam; also hurt in GEO study | spam policies; arXiv 2311.09735 |
| Fake reviews, undisclosed incentivized reviews | Review guideline violation (2026-07-24) | changelog |
| Seeding fake community threads, sockpuppets | Platform bans + trust loss | platform rules |
| llms.txt or schema as a "citation hack" | No proven effect | `../geo/llms-txt.md` |

Spam policies: https://developers.google.com/search/docs/essentials/spam-policies

## 4. Before publishing (checklist)

1. Owner check + intent lock done (`../architecture/query-ownership.md`).
2. Opening answer present, self-contained, in server HTML (curl test).
3. Every number has source + date; no number from memory.
4. Title unique; meta description written as a pitch (no fixed length rule; Google truncates by
   pixel width; ~50-60 / ~150-160 chars are heuristics; CJK about half).
5. Schema mirrors visible content only.
6. Internal links in and out with descriptive anchors.
7. Prose pass with `human-voice`.

## 5. Deliver a citability finding

Per key page: answer-first? self-contained? sourced? decision-stage (pricing, comparison,
integration, use case)? authorship/dates? Give the gap and the exact edit. Label the whole finding
ESTIMATE (citation readiness). Only measurement shows real citations (`../data/measurement.md`).
