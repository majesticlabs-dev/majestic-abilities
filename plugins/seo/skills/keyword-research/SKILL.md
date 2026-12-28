---
name: keyword-research
description: "Research search queries, buying-intent keywords, and topic coverage gaps against competitors to choose and prioritize content topics."
---

# Keyword Research Without Expensive Tools

Find content topics and prioritize them using free tools and systematic frameworks.

## Boundary

Own keyword-led topic discovery, prioritization, and coverage gaps. Editorial calendars and production capacity are out of scope.

## Required Input

Ask the user for:
1. **Niche/Industry** - What space are you in?
2. **Target Audience** - Who are you writing for?
3. **Business Goal** - Traffic, leads, sales, authority?
4. **Existing Content** - Do you have a site/blog already?
5. **Product and Competitors** - Needed only for buying-intent keywords or coverage gaps

## Example topic cluster

Use the following cluster as a brainstorming example. Merge overlapping intents and omit weak topics. A candidate does not imply a new page.

### Structure

```
                    ┌─────────────────────┐
                    │   PRIMARY KEYWORD   │  ← 1 pillar topic
                    │   (Largest Circle)  │
                    └─────────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
     ┌───────────┐     ┌───────────┐     ┌───────────┐
     │ Sub-topic │     │ Sub-topic │     │ Sub-topic │  ← 3 supporting themes
     │     A     │     │     B     │     │     C     │
     └───────────┘     └───────────┘     └───────────┘
            │                 │                 │
      ┌─────┼─────┐     ┌─────┼─────┐     ┌─────┼─────┐
      ▼     ▼     ▼     ▼     ▼     ▼     ▼     ▼     ▼
     [1]   [2]   [3]   [4]   [5]   [6]   [7]   [8]   [9]  ← 9 content pieces
```

### Process

1. **Identify Primary Keyword** - High-traffic, high-intent topic in your niche
2. **Brainstorm 3 Sub-topics** - Related themes that support the primary
3. **Generate 3 Pieces per Sub-topic** - Specific articles addressing aspects of each

### Content Types for Supporting Pieces

| Type | Example |
|------|---------|
| How-to Guide | "How to [achieve outcome] with [method]" |
| Comparison | "[Option A] vs [Option B]: Which is better for [use case]" |
| List Post | "[Number] [adjective] ways to [achieve result]" |
| Case Study | "How [persona] achieved [result] using [approach]" |
| Trend Analysis | "[Topic] trends in [year]: What's changing" |
| Expert Roundup | "[Number] experts share their [topic] strategies" |
| Beginner Guide | "[Topic] for beginners: Everything you need to know" |
| Tool Review | "Best [category] tools for [audience/use case]" |
| Problem-Solution | "Why [problem happens] and how to fix it" |

## Research Sources

Use whatever search and research tools are available plus the user's Search Console and Keyword Planner exports. Record the source and date of every volume or difficulty figure; write `unknown` when there is none. Never estimate a volume.

## Research Protocol

### Step 1: Seed Generation

```markdown
## Seed Keywords for [Niche]

### From Google Autocomplete
- [keyword] + a-z variations
- "how to [keyword]"
- "best [keyword] for"
- "[keyword] vs"

### From People Also Ask
- [question 1]
- [question 2]
- [question 3]

### From Reddit r/[subreddit]
- Top posts this month: [themes]
- Common questions: [list]
- Pain points mentioned: [list]

### From Question and Comparison Searches
- Questions: [list]
- Prepositions: [list]
- Comparisons: [list]
```

### Step 2: Competition Assessment (Manual SERP Analysis)

For each target keyword, analyze top 10 results:

| Signal | What to Look For | Opportunity If... |
|--------|------------------|-------------------|
| **Content Depth** | Subquestions answered, evidence, examples | Top results miss what the searcher needs |
| **Freshness** | Publication date, last update | Material facts or instructions have changed |
| **Format Match** | Does format match intent? | Results don't match searcher need |
| **Authority Gap** | Domain strength of rankers | Small sites ranking (not all big brands) |
| **Content Gaps** | Missing subtopics, unanswered questions | PAA questions not covered |

### Step 3: Prioritization Matrix

Group equivalent queries by intent. Compare buyer fit, observed demand, unmet needs, and the evidence the site can contribute. Distinguish Search Console impressions for this property from market-wide search volume. Record market, period, and source for estimates. Leave missing data `unknown`.

Choose the existing page that best serves each intent. Propose a new page only for a distinct need. Rank opportunities by evidence and explain the tradeoff. If the team uses a scoring model, show inputs and uncertainty.

## Buying-intent modifiers

Use in Step 1 when the goal is leads or sales. For readers close to a decision, combine the product or category with these modifiers:

- **Transactional:** pricing, plans, free trial, discount, coupon code, subscription, buy
- **Comparative:** vs [competitor], alternative, competitors, compared to, switch from
- **Evaluative:** review, pros and cons, is it worth it
- **Use-case:** best [category] for [use case], [category] for [audience], how to [solve problem] with [product]

Do not report volume without a data source.

## Coverage gaps

Use when the user has a site or names competitors. Use available sitemaps and observed pages to map topic clusters. Missing from a sitemap does not prove absence or ranking. Mark partial inventories explicitly.

| Topic | Your Content | Competitor A | Competitor B | Gap |
|-------|--------------|--------------|--------------|-----|
| [Topic 1] | Yes/No/Partial | Y/N/P | Y/N/P | Priority |
| [Topic 2] | | | | |

| Gap Type | Indicators | Priority |
|----------|------------|----------|
| Missing topic | Verified reader need with no suitable page | Assess fit |
| Shallow coverage | Your page leaves the reader's question unanswered | High |
| Outdated | A material claim has changed | Assess impact |
| Missing format | Another format better demonstrates the task | Assess usefulness |

Do not create a page per query variation; Google treats this as scaled content abuse when done to manipulate rankings or AI responses.

## Output Format

```markdown
# Keyword Research: [Niche/Topic]

## Candidate topics by intent

### Primary Keyword: [keyword]
- Monthly searches: [volume (source, date) or unknown]
- Competition: [low/medium/high]
- Intent: [informational/commercial/transactional]

### Sub-topic A: [theme]
1. [Article idea] - [target keyword] - [volume (source, date) or unknown]
2. [Article idea] - [target keyword] - [volume (source, date) or unknown]
3. [Article idea] - [target keyword] - [volume (source, date) or unknown]

### Sub-topic B: [theme]
4. [Article idea] - [target keyword] - [volume (source, date) or unknown]
5. [Article idea] - [target keyword] - [volume (source, date) or unknown]
6. [Article idea] - [target keyword] - [volume (source, date) or unknown]

### Sub-topic C: [theme]
7. [Article idea] - [target keyword] - [volume (source, date) or unknown]
8. [Article idea] - [target keyword] - [volume (source, date) or unknown]
9. [Article idea] - [target keyword] - [volume (source, date) or unknown]

## Prioritized Content Queue

| Priority | Topic | Keyword | Volume (source, date) | Difficulty | Opportunity |
|----------|-------|---------|-----------------------|------------|-------------|
| 1 | [topic] | [keyword] | [volume or unknown] | [source or unknown] | [evidence and tradeoff] |
| 2 | [topic] | [keyword] | [volume or unknown] | [source or unknown] | [evidence and tradeoff] |
| 3 | [topic] | [keyword] | [volume or unknown] | [source or unknown] | [evidence and tradeoff] |

## Candidate improvements with evidence
- [keyword 1] - [rationale]
- [keyword 2] - [rationale]
- [keyword 3] - [rationale]

## Buying-Intent Keywords (when in scope)
- [keyword] - [modifier type] - [page that should answer it]

## Content Gaps Found
[Coverage table when competitors were compared]
- [gap 1] - competitors missing [what]
- [gap 2] - outdated content on [topic]
- [gap 3] - no good [format] exists for [query]

## Reddit/Community Insights
- Top pain point: [description]
- Common question: [question]
- Terminology used: [terms]

## Next Steps
1. [ ] Create pillar content for [primary keyword]
2. [ ] Write [specific article] targeting [quick win keyword]
3. [ ] Research [sub-topic] deeper for more ideas
```

## Reddit Mining Protocol

### Search Queries
```
site:reddit.com "[niche]" + "how do I"
site:reddit.com "[niche]" + "help"
site:reddit.com "[niche]" + "struggling with"
site:reddit.com "[niche]" + "recommend"
site:reddit.com "[niche]" + "vs"
```

### What to Extract
- **Questions asked repeatedly** → Content opportunities
- **Complaints about existing solutions** → Angle differentiation
- **Terminology and slang** → Keyword variations
- **Recommended resources** → Competitor analysis
- **Upvote patterns** → Community interest, never a search volume estimate

## What This Skill Does NOT Do

- Provide exact search volume (use Keyword Planner for ranges)
- Guarantee rankings
- Replace comprehensive SEO audits
- Analyze existing site performance (use Google Search Console)
