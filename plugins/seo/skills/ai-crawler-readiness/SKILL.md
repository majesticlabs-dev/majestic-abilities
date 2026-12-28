---
name: ai-crawler-readiness
description: "Set which AI bots can read a site: robots.txt rules for AI search, user fetches, and training crawlers, plus Markdown delivery and AI-fetch analytics. Use when writing or auditing robots.txt for AI crawlers."
---

# AI Crawler Readiness

**Audience:** Developers configuring websites for AI visibility.
**Goal:** Make content discoverable, fetchable, and measurable through standard HTTP signals instead of content tricks.

## Scope

This skill covers the HTTP and transport layer. It does not write content, evaluate fact density, or generate `/llms.txt`.

| In scope | Out of scope |
|----------|--------------|
| robots.txt allowlist | Marketing copy |
| `.md` shadow routes | `/llms.txt` file content |
| `<link rel="alternate">` tag | Schema.org JSON-LD |
| HTTP `Link` response header | E-E-A-T strategy |
| `Accept: text/markdown` negotiation | Fact-density rewrites |
| AI-referrer analytics | Backlink building |

## The Six Layers

1. **robots.txt:** verify the effective policy for each relevant crawler.
2. **Markdown shadow routes:** serve a clean `.md` twin beside important HTML pages.
3. **Discovery markup:** advertise the Markdown twin in HTML with `<link rel="alternate">`.
4. **HTTP discovery:** mirror the same hint with a `Link` response header.
5. **Content negotiation:** return Markdown for `Accept: text/markdown`.
6. **Analytics:** log AI bot fetches and AI referrer traffic separately.

Check the effective crawl policy first. Markdown delivery is optional. Use layers 2–5 only for clients that benefit from them, and report other layers as not applicable. A blocked crawler cannot rely on discovery markup to override its policy.

## Bot Taxonomy

Do not conflate search visibility with training consent. There are three separate decisions:

1. **Search and index crawlers:** drive discoverability in AI search products.
2. **User-fetch agents:** fetch URLs that users paste into AI products.
3. **Training and data-use crawlers:** collect or govern content for model training.

Read `references/bot-taxonomy.md` before editing `robots.txt`. Provider bot names and policies change, so verify the current operator docs when live accuracy matters.

Preserve the current access policy unless the owner approves a change. Do not opt into training crawlers unless the site owner has explicitly approved model-training data use.

## Markdown Shadow Routes

For selected public pages, apply the same authorization, publication status, and content restrictions to both representations. HTML often includes navigation, consent UI, and scripts; Markdown should expose the content only.

| HTML URL | Markdown URL |
|----------|--------------|
| `/blog/post-slug` | `/blog/post-slug.md` |
| `/docs/guide` | `/docs/guide.md` |
| `/` | `/index.md` |

Implementation patterns:
- Static sites: publish source Markdown beside generated HTML after removing frontmatter and unresolved components.
- Server-rendered apps: route the `.md` extension to a Markdown serializer with no layout or navigation.
- CMS-backed sites: expose the raw content body through a `.md` endpoint and omit sidebars, related posts, and banners.

Markdown payload rules:
- Use `Content-Type: text/markdown; charset=utf-8`.
- Preserve the same heading hierarchy as the HTML page.
- Include a canonical marker such as `<!-- canonical: https://example.com/blog/post-slug -->`.
- Convert internal links to absolute URLs when possible.
- Keep image alt text inline so comprehension does not require fetching images.

## Discovery Signals

Every HTML page with a Markdown twin should advertise it in the HTML head:

```html
<link rel="alternate" type="text/markdown" href="/blog/post-slug.md" />
```

Also add the same relationship as an HTTP response header for clients that do not parse HTML:

```http
Link: </blog/post-slug.md>; rel="alternate"; type="text/markdown"
```

Rules:
- Keep a one-to-one mapping between HTML pages and Markdown twins.
- Use the same absolute or path-relative URL style as the canonical URL.
- If multiple `Link` values exist, combine them according to the platform's header conventions.

## Content Negotiation

Use [HTTP content negotiation](https://www.rfc-editor.org/rfc/rfc9110.html#section-12.5.1) to choose between supported representations. Honor quality weights and explicit exclusions. Default to HTML when both are equally acceptable. Never serve Markdown for `text/markdown;q=0`.

| Request URL | Accept header | Response |
|-------------|---------------|----------|
| `/blog/post` | `text/html` or absent | HTML, status 200 |
| `/blog/post` | `text/markdown` | Markdown, status 200 |
| `/blog/post.md` | any | Markdown, status 200 |

Cache rules:
- Include `Vary: Accept`.
- Key edge caches on the selected representation. Test HTML and Markdown in both request orders.
- Do not serve different factual content by User-Agent. User-Agent sniffing for different content is cloaking.

## Analytics

The reliable success signal is server-side measurement. Track both bot fetches and user referrals.

Under the site’s privacy and retention policy, collect only necessary fields. Exclude query strings, personal identifiers, and sensitive paths.
- timestamp
- path
- classified bot family and verification status
- referring host only
- selected representation
- response status
- response bytes
- verification result when IP verification is needed, without retaining raw IPs by default

Bucket AI referrers by host:
- ChatGPT: `chatgpt.com`, `chat.openai.com`
- Claude: `claude.ai`
- Perplexity: `perplexity.ai`
- Gemini: `gemini.google.com`
- Copilot: `copilot.microsoft.com`
- You.com: `you.com`

Dashboard minimums:
- daily fetch count per bot bucket and path
- daily user-referral count per referrer bucket and path
- top 20 paths by combined AI bot and AI referrer traffic
- 7-day trend per bucket

## Workflow

1. Declare scope: local-code audit or live-site audit.
2. Refresh the bot taxonomy from operator docs when live accuracy matters.
3. Audit `robots.txt` against the intended search, user-fetch, and training decisions.
4. For Google, check Search Console > Settings > Search generative AI. Check the [effective setting](https://support.google.com/webmasters/answer/16908024) for the exact property, including inherited choices, child overrides, and propagation time. `Google-Extended` is a separate data-use control.
5. For clients that need Markdown, select public URLs and follow steps 6–9. Otherwise skip to step 10.
6. Choose the generation strategy for the site's stack.
7. Add the HTML alternate link.
8. Add the HTTP `Link` response header.
9. Implement `Accept: text/markdown` with `Vary: Accept`.
10. Add structured logging for Markdown and AI navigation endpoints.
11. Build a baseline dashboard before claiming citation lift.
12. If `/llms.txt` exists, point it at the Markdown URLs.

## Output

```text
AI Crawler Readiness Audit
==========================
Layer 1 robots.txt:     [PASS/FAIL/UNKNOWN/N/A] - N bots allowed, M blocked
Layer 2 .md routes:     [PASS/FAIL/UNKNOWN/N/A] - X/Y content URLs have .md twins
Layer 3 link tag:       [PASS/FAIL/UNKNOWN/N/A] - present on N/M pages
Layer 4 Link header:    [PASS/FAIL/UNKNOWN/N/A] - sample response checked
Layer 5 negotiation:    [PASS/FAIL/UNKNOWN/N/A] - Accept: text/markdown returns 200
Layer 6 analytics:      [PASS/FAIL/UNKNOWN/N/A] - endpoints instrumented Y/N

Priority Fixes:
1. [specific change]
2. [specific change]
3. [specific change]
```

## Caveats

- Major AI providers have not promised to read `/llms.txt`, Markdown alternates, or alternate `Link` headers. Treat them as discoverability hedges. Google states that Search, including its AI features, ignores `llms.txt` and special Markdown files.
- Schema.org JSON-LD helps Google search features, but there is no public evidence that current chat LLMs parse JSON-LD when answering.
- Meta AI tags, HTML comments, and dedicated "AI info pages" are unproven. Skip them unless there is measurable demand.
