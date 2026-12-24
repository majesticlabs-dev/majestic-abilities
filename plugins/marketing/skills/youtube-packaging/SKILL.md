---
name: youtube-packaging
description: Analyze YouTube channels for normalized outliers, repeatable title and thumbnail patterns, and ownable topic gaps.
---

# YouTube Packaging

## Boundary

Analyze packaging and topic signals, not copy competitors or guarantee views. Public data is incomplete and must be labeled accordingly. YouTube API Developer Policies restrict derived metrics and cross-owner aggregation of API Data. Do not build API-based scoring or storage without approval; say so and limit the work to a manual, labelled reading of public pages.

## Required Inputs

- Target channel, audience, and business goal
- Competitor channels or discovery queries
- Time window and video format
- Available public metrics and the user’s credible proof or production assets

## Workflow

1. Build a relevant channel set and record the selection method.
2. Estimate each channel’s recent baseline by comparable format and age. Do not compare view counts from before and after a counting change (see the reference).
3. Flag normalized outliers and note data limitations.
4. Classify promise, tension, specificity, authority, format, title, and thumbnail patterns.
5. Separate repeated patterns from one-off anomalies.
6. Find gaps the user can credibly own with distinct evidence or perspective.
7. Draft title and thumbnail concepts as hypotheses. For long-form videos, test up to 3 with YouTube Studio A/B testing (winner by watch time; not available for Shorts), then define production needs.

## Output

1. **Channel set and confidence**
2. **Normalized outlier table**
3. **Repeated pattern and anomaly analysis**
4. **Ownable content gaps**
5. **Packaging concepts and production recommendations**

## Quality Gate

- Raw views are not compared across unlike channels.
- No title or thumbnail is copied.
- The user can substantiate every proposed promise.
- Recommendations include counterevidence and production cost.

## Reference

Use [data-currentness.md](references/data-currentness.md) to check what public data supports before analysis.
