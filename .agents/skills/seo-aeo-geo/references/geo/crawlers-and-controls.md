# AI crawlers and control matrix (2026)

Verified 2026-12-18 against vendor docs (URLs inline). Script: `../../scripts/check_crawlers.py`.

## 1. Bot matrix

| Token | Vendor | Job | Blocking costs AI citations? | robots.txt honored? |
|---|---|---|---|---|
| Googlebot | Google | Search index (also AI Overviews / AI Mode) | **Yes** (and classic Search) | Yes |
| Bingbot | Microsoft | Bing index (Copilot grounding) | **Yes** | Yes |
| OAI-SearchBot | OpenAI | ChatGPT search index | **Yes** | Yes |
| Claude-SearchBot | Anthropic | Claude search index | **Yes** | Yes |
| PerplexityBot | Perplexity | Perplexity index | **Yes** | Docs recommend allowing it; honoring not stated explicitly |
| Applebot | Apple | Siri / Spotlight / Safari | Yes (Apple surfaces) | Yes |
| ChatGPT-User | OpenAI | Live fetch for a user request | Reduces live answers | "robots.txt rules may not apply" |
| Claude-User | Anthropic | Live fetch for a user request | Reduces live answers | **Yes** (Anthropic honors robots for all its bots) |
| Perplexity-User | Perplexity | Live fetch for a user request | Reduces live answers | "generally ignores robots.txt rules" |
| GPTBot | OpenAI | Training | No | Yes |
| ClaudeBot | Anthropic | Training | No | Yes |
| CCBot | Common Crawl | Open dataset (used for training by many) | No | Yes |
| Bytespider | ByteDance | Training/AI (feeds some Chinese AI apps) | Market-dependent | Vendor docs not verified |
| OAI-AdsBot | OpenAI | Checks pages submitted as ChatGPT ads | No (ads only) | Not stated |
| GoogleOther | Google | Generic non-Search fetches | No | Yes |
| Google-CloudVertexBot | Google | Crawls that site owners request to build Vertex AI Agents | No | Yes |
| Google-Extended | Google | **Control token, not a crawler**: training + grounding in Gemini/other gen-AI products, **not Search** | No for Search/AIO/AI Mode | Yes (robots token) |
| Applebot-Extended | Apple | Control token: Apple foundation-model training | No | Yes |
| `__usage_ai-training` | IETF aipref draft | Training preference token (see section 2) | No | Google: early 2027 |

Sources: OpenAI https://developers.openai.com/api/docs/bots; Anthropic
https://support.claude.com/en/articles/8896518 (dated 2026-11-04); Perplexity
https://docs.perplexity.ai/guides/bots; Google https://developers.google.com/crawling/docs/google-extended
and common crawlers list https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers;
Apple https://support.apple.com/en-us/119829. Meta-ExternalAgent, Amazonbot, DuckAssistBot:
not verified in this pass; check vendor docs before you write rules for them.

IP verification: OpenAI publishes `openai.com/searchbot.json`, `gptbot.json`, `chatgpt-user.json`,
`adsbot.json`; Perplexity `perplexity.ai/perplexitybot.json`, `perplexity-user.json`; Anthropic
`claude.com/crawling/bots.json`; Google and Apple verify via reverse DNS. A user-agent string is a
label, not proof.

## 2. Control matrix (what each switch does)

| Goal | Control | Source |
|---|---|---|
| Stay out of Google AI Overviews, AI Mode, Discover gen-AI | Search Console **"Search generative AI"** control (exclude). Not a ranking signal for other Search; does not affect training | https://developers.google.com/search/docs/fundamentals/gen-ai-controls |
| Be eligible for Google AI features | The same control must be **included** + page indexed + snippet-eligible | AI-optimization guide |
| Limit what Google AI quotes | `nosnippet`, `max-snippet` can stop use "as a direct input for AI Overviews and AI Mode"; `data-nosnippet` excludes a passage | gen-ai-controls |
| Remove from Google entirely | `noindex` (also removes from AI features) | gen-ai-controls |
| Opt out of Gemini/other Google gen-AI training + grounding (not Search) | `User-agent: Google-Extended` + `Disallow: /` | google-extended doc |
| Opt out of OpenAI / Anthropic training, keep citations | Disallow GPTBot / ClaudeBot only; keep OAI-SearchBot / Claude-SearchBot / Claude-User allowed | vendor docs |
| Generic "no AI training" preference | `User-agent: __usage_ai-training` (IETF aipref draft). Google docs: support "in early 2027" (how it maps to Google-Extended: UNVERIFIED); Anthropic recognizes a training-preference signal since 2026-10-30; OpenAI: no primary statement (UNVERIFIED) | gen-ai-controls; Anthropic help 8896518 |
| Opt out of Apple training | `Applebot-Extended` disallow | Apple 119829 |
| Cloudflare Content Signals | `Content-Signal:` lines in robots.txt with `search`, `ai-input`, `ai-train` (newer docs also describe a `use` field). Preference only, not enforcement | developers.cloudflare.com/bots/additional-configurations/managed-robots-txt (excerpt, not fully read) |

The Search Console control is separate from Google-Extended. Google-Extended does NOT remove a
site from AI Overviews or AI Mode.

## 3. The most expensive mistake

A site meant to opt out of training blocks everything AI (robots wildcard, CDN "block AI bots"
toggle) and takes out OAI-SearchBot, Claude-SearchBot, PerplexityBot or Bingbot. Result: no AI
citations. Flag any rule that blocks a search-index bot. Separate "opted out of training" (fine if
intended) from "opted out of being cited" (almost never intended). Training-bot policy is a business
decision for the owner.

## 4. Beyond robots.txt (open is necessary, not sufficient)

- CDN/WAF bot rules returning 403/challenge to the bot UA or IP. Cloudflare has managed AI-crawler
  blocking and bot-fight modes; check them with the Cloudflare API MCP (zone WAF/bot settings) and
  bot traffic by user agent. Label the result MEASURED only from real logs.
- Content not in initial HTML (see `../technical/rendering.md`).
- Redirect chains, dead URLs, canonical to another version.
- Deeply buried pages with thin internal linking.

External checks the agent can run: fetch as the bot UA and confirm 200 (not 403/503), read robots
rules, confirm main text in raw HTML. Owner-access checks: WAF/CDN config, server/CDN logs for bot
status codes. If the agent lacks access, ask the owner for the export and give the exact filter.

## 5. Logs: what you can and cannot see

- Log-confirmable by UA: Googlebot, Bingbot, OAI-SearchBot, GPTBot, ChatGPT-User, ClaudeBot,
  Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Applebot.
- Not isolable by UA: Google AI features (same Googlebot), Copilot (Bing index). For these use
  referrers and the first-party reports (`../data/measurement.md`).
- Crawl is not referral: many fetches per human visit. Count bots and humans separately.

## 6. Deliver a crawler finding

Per search-index bot: allowed/blocked (DETERMINISTIC, quote the robots lines). Search Console
gen-AI control: included / excluded / not assessed (needs owner access). WAF: tested 200/403 as UA
(DETERMINISTIC for that fetch) or not assessed. Give the exact robots.txt change.
