---
name: ai-search-visibility-foundation
disable-model-invocation: true
description: "Build a site-level AI search visibility program with implementation evidence."
metadata:
  requires: "seo-audit,llms-txt-builder,ai-crawler-readiness,schema-architect,aeo-scorecard"
---

# AI Search Visibility Foundation

Establish the visibility foundation for the site described in the user's request. Complete the phases in order. Report implementation and measurement evidence without promising rankings, recommendations, or citations.

## Phase 1: Establish The Baseline

Invoke the `seo-audit` skill.

Record the audit date, domain and URL scope, technical SEO state, content quality, E-E-A-T signals, entity trust signals, and AI/GEO readiness. Separate site-wide blockers from page-level improvements and retain the URLs or evidence behind each finding.

Record the Search Console Search generative AI control setting and Generative AI performance report data. Check the [effective setting](https://support.google.com/webmasters/answer/16908024) for each property, including inherited settings and overrides. An unavailable [report](https://support.google.com/webmasters/answer/16984139) can reflect limited impressions. Record missing evidence as unknown.

Use `seo-audit` as an inventory framework, not as authority for undocumented ranking mechanics. Do not treat leaked signal names, fixed ranking stages, universal scoring weights, domain-authority caps, sandbox timelines, keyword-density targets, or character-count rules as established facts. Verify remediation claims against current primary documentation, label unsupported mechanics as hypotheses, and do not use them as gates or promises.

Do not claim improvement without this baseline.

## Phase 2: Define The Entity Model

Use [entity-consistency.md](references/entity-consistency.md).

Audit current company, product, category, specialization, leadership, location, audience, and differentiator statements across first-party and trusted third-party sources. Produce a factual target set and an inconsistency remediation list.

Do not invent founding details, leadership, credentials, achievements, categories, or third-party recognition.

## Phase 3: Build AI Navigation

Invoke the `llms-txt-builder` skill.

If a target client uses it, create or propose `/llms.txt` using canonical URLs for the homepage, core products or services, major categories, documentation, pricing, contact, support, and high-value resources. Validate every included link and keep descriptions factual.

Treat `/llms.txt` as a navigation aid and discoverability hedge, not a ranking or citation guarantee.

## Phase 4: Configure Crawler Readiness

Invoke the `ai-crawler-readiness` skill.

Assess each applicable layer. Mark Markdown delivery and discovery as optional when no client needs them. [Google Search does not require these files](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

1. robots policy by search, user-fetch, and training crawler purpose
2. Markdown shadow routes for priority content
3. HTML alternate links
4. HTTP `Link` headers
5. `Accept: text/markdown` negotiation with correct caching behavior
6. server-side bot and AI-referrer analytics

Verify current provider bot names and policies before changing a live robots policy. Do not opt into model-training crawlers without explicit site-owner approval.

## Phase 5: Implement Structured Data

Invoke the `schema-architect` skill.

Audit and implement only schema types supported by visible page content and the site's search goals. Validate JSON-LD with the relevant Google and Schema.org tools. Record pass, fail, and unsupported outcomes.

Structured data supports classic search and rich results. Google says it is not required for AI Overviews or AI Mode. Do not claim that chat LLMs use it as a direct citation signal.

## Phase 6: Create The Measurement Baseline

Invoke the `aeo-scorecard` skill.

Define priority queries, comparison brands, observation method, visibility and citation evidence, bot and referral measurements, owners, and review cadence. Treat generic target percentages as hypotheses until the site's own baseline and economics justify them.

Repeated observations must preserve the same query set and method closely enough to support comparison.

## Phase 7: Report

Return:

1. dated baseline audit and scoped URL inventory
2. target entity triplets and inconsistency actions
3. `/llms.txt` status and link-validation result
4. six-layer crawler-readiness results
5. structured-data implementation and validator results
6. AEO scorecard baseline, owners, and next review date
7. blockers, unknowns, and unproven assumptions

Distinguish `IMPLEMENTED`, `VALIDATED`, `BLOCKED`, and `NOT APPLICABLE`. Never report expected visibility lift as observed performance.

## Installation

Install the cookbook and its dependencies:

```sh
npx skills add majesticlabs-dev/majestic-marketplace --skill ai-search-visibility-foundation \
  seo-audit llms-txt-builder ai-crawler-readiness \
  schema-architect aeo-scorecard
```

## Hard Gates

- Do not prescribe remediation without a dated domain and URL scope plus baseline evidence from current, attributable sources; undocumented ranking mechanics cannot justify a gate.
- Do not publish entity statements that lack first-party evidence or an attributable trusted source.
- Every URL included in `/llms.txt` must resolve and represent the described canonical resource.
- Record pass or fail evidence for each applicable crawler-readiness layer; later layers cannot compensate for a blocking robots policy.
- Structured data must match visible content and pass the applicable validator before being marked validated.
- Do not claim ranking, visibility, recommendation, referral, or citation lift without a comparable baseline and repeated observations.

Back link checks, HTTP response checks, structured-data validation, and analytics instrumentation with repository tests, deployment checks, or monitoring where the consuming project supports them.
