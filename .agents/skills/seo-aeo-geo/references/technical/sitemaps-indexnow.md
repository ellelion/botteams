# Sitemaps, submission and IndexNow

Verified 2026-12-18.

## 1. Sitemap rules (Google)

Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap and
changelog entries 2026-11-27 and 2026-12-07.

- The sitemap lists only indexable canonical URLs: 200, self-canonical, no noindex, not robots-blocked.
  It is a "please index these" list, not a route dump.
- Max 50,000 URLs or 50 MB uncompressed per file. Above that, use a sitemap index.
- **Nested sitemap index files are not supported** (an index cannot point to another index).
- HTML sitemaps cannot be submitted as sitemaps (they are fine as navigation for users).
- `<lastmod>`: W3C Datetime format; give a time zone if you give a time. Google uses lastmod only if
  it is "consistently and verifiably accurate". Use the real content change date, never build time.
- `changefreq` and `priority` are ignored by Google.
- Remove 404/410 and redirected URLs from the sitemap.
- Reference the sitemap in robots.txt with an absolute `Sitemap:` line.

## 2. Submission

| Engine | How | Notes |
|---|---|---|
| Google | Search Console Sitemaps report, or `sitemaps.submit` API | Check status via OpenPanel GSC tools or `scripts/gsc.py sitemaps` |
| Bing | Bing Webmaster Tools, or `SubmitSitemap` API; IndexNow for URLs | Bing also powers Copilot grounding |
| Yandex | Yandex Webmaster (API v4); IndexNow | `recrawl/queue` API was flaky (HTTP 504) in Nov 2026 internal tests; prefer IndexNow |

Which properties are verified, and with which account: run `python3 ~/.claude/seo/seo.py doctor <site>`.
Do not infer from a registry file.

## 3. IndexNow

Source: https://www.indexnow.org/documentation and https://www.indexnow.org/searchengines.json
(fetched 2026-12-18).

- Participants (2026-12-18): Bing, Yandex, Seznam, Naver, Yep, Internet Archive, Amazonbot.
  **Google does not participate.**
- One submission to `https://api.indexnow.org/indexnow` is shared with all participants.
- Up to 10,000 URLs per POST. Key: 8-128 chars (a-z, A-Z, 0-9, dash), hosted as a text file.
- `keyLocation`: if the key file is not at the root, submissions are valid only for URLs under the
  key file's directory.
- Responses: 200 OK, 202 Accepted (key validation pending), 400 bad request, 403 key not valid,
  422 URLs not under host/key scope, 429 too many requests.
- Submit on publish, update and delete (deleted URLs should return 404/410).
- Bing quota for the Webmaster `SubmitUrl` API is per site and changes; call
  `GetUrlSubmissionQuota` live instead of trusting a number.

## 4. Verify

- `curl -s https://example.com/sitemap.xml | grep -c "<loc>"` and spot-check 3 URLs: 200 + self-canonical.
- No sitemap URL is noindexed, disallowed or redirected.
- GSC sitemap status shows no errors; Bing shows the sitemap processed.
- IndexNow POST returned 200 or 202; log the response code.
