# ASO (app-store surfaces only)

Load only when the repo has app-store surfaces (fastlane metadata, store listings, app manifests,
AASA, assetlinks) or the task is a store listing. Verified 2026-12-18 for the items marked [V];
[R] = vendor consensus, Apple/Google do not publish weights.

## 1. Apple App Store

| Field | Limit | Indexed for search |
|---|---|---|
| App name | 30 chars | Yes (strongest) [R] |
| Subtitle | 30 chars | Yes [R] |
| Keyword field | 100 chars, comma-separated | Yes (hidden) [V] |
| Promotional text | 170 chars | No [V] |
| Description | 4000 chars | No on iOS [R] |

- Do not repeat a word across name, subtitle and keywords [R]. No competitor trademarks.
- Product Page Optimization: test up to 3 treatments of icon/screenshots/previews [V].
- Custom Product Pages: up to 70 per app; can carry their own keywords and appear in search [V]
  (https://developer.apple.com/app-store/custom-product-pages/, checked 2026-12-18).
- In-App Events: up to 10 live; name 30 chars + short description 50 chars [V].
- Ratings and engagement affect ranking (Apple says user behavior and ratings; weights not
  published). Respond to negative reviews.

## 2. Google Play

| Field | Limit | Indexed |
|---|---|---|
| Title | 30 chars | Yes |
| Short description | 80 chars | Yes |
| Full description | 4000 chars | Yes |

- No hidden keyword field. Write the full description for people; keyword stuffing breaks policy
  (no density target).
- No promo words ("free", "best", "#1") or emoji in title/short description; policy [V].
- Store Listing Experiments for A/B. Custom store listings: up to 50, targetable by country,
  keywords and audiences (https://support.google.com/googleplay/android-developer/answer/9867158) [V].

## 3. Conversion levers (typical order) [R]

Icon -> first 2-3 screenshots -> preview video -> rating score and volume -> review replies.
Lead screenshots with the value, add captions, localize per market.

## 4. Rating prompts

- iOS `requestReview`: system-limited to 3 prompts per 365 days per user; never gate behind a
  button or pre-filter by sentiment [V].
- Android In-App Review API: quota not published; the dialog may not show; same no-gating rule [V].
- Ask after a success moment, never on first launch.

## 5. Repo surfaces

- fastlane deliver (iOS): `fastlane/metadata/<locale>/` `name.txt`, `subtitle.txt`, `keywords.txt`,
  `description.txt`, `promotional_text.txt`, `release_notes.txt`.
- fastlane supply (Android): `fastlane/metadata/android/<locale>/` `title.txt`,
  `short_description.txt`, `full_description.txt`, `changelogs/`, `images/`.
- Checks: char limits, no iOS keyword duplication, locale dirs consistent, release notes current.
- PPO, Custom Product Pages, In-App Events, custom store listings live in the store consoles: flag
  them as owner actions, not code changes.

## 6. Web <-> app bridges (in the website repo)

- iOS Smart App Banner: `<meta name="apple-itunes-app" content="app-id=APPID">`.
- Universal Links: `/.well-known/apple-app-site-association` (HTTPS, JSON, no redirect).
- Android App Links: `/.well-known/assetlinks.json` + `autoVerify` intent filters.
- `SoftwareApplication` / `MobileApplication` JSON-LD on the marketing page: real ratings only
  (see `technical/structured-data.md`).
