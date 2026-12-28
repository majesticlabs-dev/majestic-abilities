---
name: llms-txt-builder
description: "Create or audit an llms.txt index of authoritative site pages."
---

# llms.txt Builder

**Audience:** Site owners wanting AI visibility
**Goal:** Generate llms.txt file for AI system navigation

## What is llms.txt?

A file at `https://yoursite.com/llms.txt` that helps AI systems understand site structure.

Google Search, including AI Overviews and AI Mode, ignores llms.txt. Build it for agents that fetch docs; do not promise search visibility.

## Format

```
# Site Name
> Brief description of the site and its purpose

Support: support@example.com

## Main Sections

- [Section Name](URL): Description of this section
- [Products](URL): Description of products/services
- [Blog](URL): Description of blog content

## Key Resources

- [Getting Started Guide](URL): Description
- [API Documentation](URL): Description
- [Pricing](URL): Description
```

Only the H1 is required. Each H2 section is a list of `[name](https://example.com/docs): note` links. Link to Markdown versions where they exist. A file may live at a subpath (`/docs/llms.txt`) and covers URLs under it. An optional `Base URL:` line resolves relative links. See https://llmstxt.org/.

## Best Practices

- Keep descriptions concise (1 sentence each)
- Prioritize most important pages (top 10-15)
- Update when site structure changes
- Include key landing pages for each persona
- Use consistent formatting

## Content Priority

**Must Include:**
- Homepage
- Core product/service pages
- Main category pages
- Contact/support

**Should Include:**
- Popular blog posts
- Key documentation
- Pricing page
- About/team page

**Consider:**
- Case studies
- Integration pages
- API docs
- Changelog

## Workflow

1. Scan site structure (glob for main pages)
2. Identify priority pages per section
3. Write concise descriptions
4. Format as llms.txt
5. Validate links work
6. Recommend placement in root

## Output

```
# [Site Name]
> [One-line site purpose]

Support: support@example.com

## Main Sections
[3-5 core sections with links]

## Key Resources
[5-10 important pages]
```
