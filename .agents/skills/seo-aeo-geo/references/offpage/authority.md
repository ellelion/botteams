# Off-page authority: links, PR, mentions, community, source gaps

Verified 2026-12-18. Boundary: research, prospect lists, briefs and drafts are fine. Sending
outreach, posting, commenting, submitting or buying anything needs explicit user approval in the
session. A result counts only when the link or mention is live and verified.

## 1. Google link rules (DOC)

Sources: https://developers.google.com/search/docs/essentials/spam-policies#link-spam and
https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- Link spam: buying/selling links for ranking, excessive link exchanges, PBNs, automated link
  building, keyword-rich anchor links in articles, guest posts or press releases on other sites,
  keyword-rich hidden or low-quality widget/footer links, forum/comment link drops.
- Paid or sponsored links are fine **with** `rel="sponsored"` (or `nofollow`). UGC: `rel="ugc"`.
- Expect UGC hosts (Medium, Dev.to, forums) to nofollow links. Value there = mention + referral,
  not PageRank.
- Google's AI guide: "seeking inauthentic 'mentions' across the web isn't as helpful as it might
  seem". Earn mentions; do not manufacture them.

## 2. Build the asset first

Order: asset -> outreach -> link. Assets that earn links:
- **Original data** (surveys, scans, benchmarks, censuses) with a method page and a dated, citable
  summary. Best link magnet; also the best GEO evidence.
- Free tools / calculators / checkers.
- Comparison and "best X for Y" pages worth pointing at.
- Recurring data drops (monthly index, weekly brief).

## 3. Tactics (allowed)

- **Digital PR:** pitch the finding, not the product; link the study page. Journalist-sourcing
  services (e.g. HARO, owned by Featured.com since 2025-04 per press releases; Qwoted, Featured):
  answer with a quotable, attributed stat.
- **Unlinked-mention reclamation:** find mentions without a link; send a short ask. A mention
  without a link still helps people and AI answers find the brand; do not treat it as failure.
- **Resource pages, curated lists, newsletters:** pitch on merit; paid inclusion carries
  `rel="sponsored"`.
- **Listee/partner links:** make it easy for featured products to link back (badges with plain links).
- **Launches:** Product Hunt, Show HN only with a genuinely useful, fast page without a signup wall.
- **Community participation:** answer real questions with specific help; mention your page only
  where it answers the question; disclose affiliation; follow each community's own self-promotion
  rules (they differ per subreddit/forum). Real accounts only. No sockpuppets, bought votes or
  seeded threads.
- **Reddit weight is category-dependent.** It is heavier for experience questions and on some
  engines; "Reddit dominates AI citations" is outdated (see `../content/evidence-base.md`).

## 4. Anchor text

- Anchor names the destination ("<name> <type>", "<study name>"), not a number or "click here".
- Numbers and dates stay in the surrounding sentence.
- Never script one identical anchor across many hosts. Vary naturally; localize anchors per locale.
- Do not add links whose target is not what the sentence is about.
- Syndicated copies: canonical to the original where the host allows; few links, only where they
  help the reader. No fixed "link floor" per article.

## 5. Source-gap method (GEO off-site layer)

A source gap = a page, review, directory, thread, video or doc that shapes AI answers in your
category while your brand is missing, stale, thin or out-positioned there.
1. Build the prompt set and query list (see `../data/measurement.md`).
2. Pull cited URLs: DataForSEO AI Overview references, AI Mode references, LLM responses with
   `web_search: true` (see `../data/keywords-serp.md` Workflow B).
3. Per cited URL: query/prompt, engine, URL, type (listicle, docs, thread, video, review, competitor,
   us), are we mentioned, draft action.
4. Sort by citation frequency across prompts. Fix existing sources first (get into the roundup, fix
   the stale review, earn the comparison entry, improve the docs) before writing new owned pages.
5. Label ESTIMATE unless the citations were pulled live (then MEASURED with date + engine).

## 6. Portfolio rule

Sitewide links between domains you own: `rel="nofollow"`. Editorial dofollow on one contextual page
(e.g. /about). Same-owner sitewide dofollow footers look like a link network.

## 7. Measure

- Referring domains: Search Console Links report (free, partial); DataForSEO Backlinks API
  (`/v3/backlinks/summary/live`, `/referring_domains/live`, `/backlinks/live`,
  `/competitors/live`, `/domain_intersection/live`; billed per task + rows; may need a separate
  Backlinks subscription on the account: check before use; log spend).
- Referral sessions from the source (analytics).
- Mentions: alerts + DataForSEO LLM mentions for AI answers.
- Never report "links built" from outreach sent; only live, verified URLs with rel noted.
