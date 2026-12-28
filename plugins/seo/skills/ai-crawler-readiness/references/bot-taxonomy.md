# AI Bot Taxonomy

Use this reference when auditing `robots.txt` for AI visibility.

Provider bot names and policies change. Verify current operator documentation before deploying a live policy change.

## Operator Documentation

- OpenAI bot docs: `https://developers.openai.com/api/docs/bots`
- Anthropic crawler docs: `https://support.claude.com/en/articles/8896518`
- Google crawler docs: `https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers`
- Google Search generative AI control: `https://support.google.com/webmasters/answer/16908024`
- Applebot docs: `https://support.apple.com/en-us/119829`
- Perplexity bot docs: `https://docs.perplexity.ai/docs/resources/perplexity-crawlers`

## Search And Index Crawlers

Allow these when the site owner wants visibility in search-backed AI products.

| Bot | User-Agent token | Operator | Notes |
|-----|------------------|----------|-------|
| OAI-SearchBot | `OAI-SearchBot` | OpenAI | ChatGPT Search index |
| Claude-SearchBot | `Claude-SearchBot` | Anthropic | Claude Search index |
| PerplexityBot | `PerplexityBot` | Perplexity | Search index and answers |
| Applebot | `Applebot` | Apple | Crawls webpages for Apple search and assistant surfaces |
| Googlebot | `Googlebot` | Google | Classic search and AI Overviews source |
| Bingbot | `Bingbot` | Microsoft | Bing search and Copilot source |

## User-Fetch Agents

Allow these when the site owner wants AI products to fetch URLs that users paste directly.

| Bot | User-Agent token | Operator | Notes |
|-----|------------------|----------|-------|
| ChatGPT-User | `ChatGPT-User` | OpenAI | User-initiated URL fetches |
| Claude-User | `Claude-User` | Anthropic | User-initiated URL fetches |
| Perplexity-User | `Perplexity-User` | Perplexity | User-initiated URL fetches |

OpenAI says robots.txt rules may not apply to `ChatGPT-User`; Perplexity says `Perplexity-User` generally ignores them. Use WAF rules with published IP ranges if access must be restricted. `Google-Agent` (Google-hosted agents) is also user-triggered and generally ignores robots.txt.

## Training And Data-Use Crawlers

Treat these as a separate consent decision. They are not required for search or user-fetch visibility.

| Bot | User-Agent token | Operator | Controls |
|-----|------------------|----------|----------|
| GPTBot | `GPTBot` | OpenAI | Training data collection |
| ClaudeBot | `ClaudeBot` | Anthropic | Training data collection |
| Google-Extended | `Google-Extended` | Google | Gemini data-use control; verify current policy |
| Applebot-Extended | `Applebot-Extended` | Apple | Apple Intelligence data-use control; pair with `Applebot` crawler policy |
| Bytespider | `Bytespider` | ByteDance | Training data collection |
| Meta-ExternalAgent | `Meta-ExternalAgent` | Meta | Training and agent data collection |

Anthropic also honors a general no-AI-training preference signal (since 2026-10-30); a rule naming `ClaudeBot` overrides it. Google says it intends to support `user-agent: __usage_ai-training` in early 2027. Check both docs before writing training rules.

## Preserve the existing crawl policy

1. Check the [group selection rules](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) and [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.1). Named groups replace the wildcard group for the matching crawler. Multiple groups matching the same token can combine.
2. Keep the wildcard rules alone if they already express the desired policy. For a needed exception, copy the full applicable rules, including specific `Allow` exceptions, before changing the approved paths. Keep restrictive environments closed. Never add a blanket `Allow: /` to override a blocked site.
3. Decide training separately. Omitting a named group can leave that crawler allowed by the wildcard policy. Check each operator's documented controls. Treat a missing rule as an unknown owner preference.
4. Compare effective decisions before and after for representative public, excluded, and exception paths. Check existing named groups too. Use authentication for private content. User-triggered fetches can ignore robots rules.

## Example policy

This example restricts a search crawler further than the general policy and disallows three training tokens. Adapt the entire policy to the owner's decisions.

```text
User-agent: *
Disallow: /account/
Disallow: /internal/
Allow: /internal/public/

User-agent: OAI-SearchBot
Disallow: /account/
Disallow: /internal/
Allow: /internal/public/
Disallow: /archive/

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

Sitemap: https://example.com/sitemap.xml
```

For an approved training opt-in, first compare the resulting policy with the site's general rules. Preserve all restricted paths and exceptions. Review `Applebot-Extended` separately from `Applebot`.

## Audit Checklist

- Search and index bots match the site's visibility goal.
- User-fetch agents are not accidentally blocked.
- Training and data-use tokens reflect explicit consent, not generic visibility goals.
- `Applebot` is treated as the crawler; `Applebot-Extended` is not treated as a crawler.
- `Sitemap:` is present.
- Crawl delays are not excessive for allowed crawlers.
- WAF or bot-protection settings do not silently block the bots allowed in `robots.txt`.
