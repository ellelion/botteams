# llms.txt: the honest verdict

Verified 2026-12-18. Script: `../../scripts/check_llms_txt.py`.

## What it is

A community proposal (llmstxt.org): a Markdown file at `/llms.txt` that maps a site's key pages;
optional `/llms-full.txt` with full docs text. Not a standard, not a permission file, not a
ranking signal.

## Who reads it

- **Google Search: no.** Google's AI-optimization guide says you do not need "AI text files" and
  Google Search ignores them; changelog 2026-06-15 added a note on Google Search's use of llms.txt.
  Source: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- **OpenAI, Anthropic, Perplexity:** their crawler docs (fetched 2026-12-18) make no commitment to
  read it. Secondary claims that one of them uses it: UNVERIFIED.
- An agent that already loaded a page may follow a visible link to `/llms.txt` (single anecdotal
  test, Aug 2026: UNVERIFIED as a general effect).

## Verdict

- Optional. Never report a missing llms.txt as a critical gap or a GEO lever. A clean llms.txt on a
  weak site is still a weak site.
- Real use: documentation-heavy sites and developer tools, where `llms-full.txt` lets people paste
  docs into a coding assistant.
- If a portfolio policy requires it (see `~/Desktop/root/wiki/shared/seo-aeo-geo.md`), ship it as
  cheap hygiene: plain Markdown, H1 = site name, one-line summary, key URLs, served as text, plus a
  visible same-origin footer link (no hidden or 1px injection; that is cloaking).

## Deliver a finding

Presence and validity = DETERMINISTIC. Impact on visibility = none proven; say so. If a prospect
was sold llms.txt as a shortcut, say plainly that it is not one.
