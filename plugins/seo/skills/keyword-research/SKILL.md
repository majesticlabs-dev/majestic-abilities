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

## The 6 Circles Method

Generate 13 content ideas from a single seed keyword using nested topic clusters.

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

### Step 1: Seed Generation (50-100 keywords)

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
| **Freshness** | Publication date, last update | Top results are 2+ years old |
| **Format Match** | Does format match intent? | Results don't match searcher need |
| **Authority Gap** | Domain strength of rankers | Small sites ranking (not all big brands) |
| **Content Gaps** | Missing subtopics, unanswered questions | PAA questions not covered |

### Step 3: Prioritization Matrix

Score each keyword 1-10 from recorded evidence; leave a cell `unknown` without it:

| Keyword | Demand | Competition | Intent Fit | Opportunity |
|---------|--------|-------------|------------|-------------|
| [keyword] | [1-10] | [1-10, lower=easier] | [1-10] | Demand - Competition |

**Prioritize:** Opportunity score >3, Intent fit >6

### Sweet Spot Targets

| Site Stage | Monthly Search Volume | Competition Level |
|------------|----------------------|-------------------|
| New site (0-6 months) | 100-500 | Low |
| Growing site (6-18 months) | 500-2,000 | Low-Medium |
| Established site (18+ months) | 1,000-10,000 | Medium |

## Buying-intent modifiers

Use in Step 1 when the goal is leads or sales. For readers close to a decision, combine the product or category with these modifiers:

- **Transactional:** pricing, plans, free trial, discount, coupon code, subscription, buy
- **Comparative:** vs [competitor], alternative, competitors, compared to, switch from
- **Evaluative:** review, pros and cons, is it worth it
- **Use-case:** best [category] for [use case], [category] for [audience], how to [solve problem] with [product]

Do not report volume without a data source.

## Coverage gaps

Use when the user has a site or names competitors. Inventory the sitemaps (yours and competitors'), map the pages into topic clusters, then list the gaps.

| Topic | Your Content | Competitor A | Competitor B | Gap |
|-------|--------------|--------------|--------------|-----|
| [Topic 1] | Yes/No/Partial | Y/N/P | Y/N/P | Priority |
| [Topic 2] | | | | |

| Gap Type | Indicators | Priority |
|----------|------------|----------|
| Missing topic | Competitor ranks, you don't | High |
| Shallow coverage | Your page leaves the reader's question unanswered | High |
| Outdated | No update in 12+ months | Medium |
| Missing format | They have video, you don't | Medium |

Do not create a page per query variation; Google treats this as scaled content abuse when done to manipulate rankings or AI responses.

## Output Format

```markdown
# Keyword Research: [Niche/Topic]

## 6 Circles Content Plan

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
| 1 | [topic] | [keyword] | [volume or unknown] | [1-10 or unknown] | [score or unknown] |
| 2 | [topic] | [keyword] | [volume or unknown] | [1-10 or unknown] | [score or unknown] |
| 3 | [topic] | [keyword] | [volume or unknown] | [1-10 or unknown] | [score or unknown] |

## Quick Wins (Low Competition, Decent Volume)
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
- **Upvote patterns** → Topic demand signals

## What This Skill Does NOT Do

- Provide exact search volume (use Keyword Planner for ranges)
- Guarantee rankings
- Replace comprehensive SEO audits
- Analyze existing site performance (use Google Search Console)
