# YouTube Data Currentness Checks

Verify before analysis and record the date:

- which public metrics the interface and API currently expose, and which are estimates
- whether view, like, and comment counts are visible for every channel in the set
- current handling of Shorts, live, premiere, and members-only formats in public counts
- publication dates and whether a video was re-uploaded, unlisted, or edited after release
- current advertising, disclosure, and paid-promotion labeling rules for the format

Public data is incomplete. Impressions, click-through rate, average view duration, traffic source, and audience retention are creator-only and cannot be inferred from public counts. Do not treat subscriber counts as precise, compare raw views across channels of unlike size or age, or present a single high-performing video as a repeatable pattern without a baseline. Label every estimated baseline as an estimate and state the comparison window.

## View counting changes (checked 2026-12-28)

- Shorts: from 2025-03-31 a view is any start or replay.
- Long-form and Live: public views count at play start (API revision history entry 2026-08-27); Analytics keeps engaged views.
- From 2026-11-16 public counts include TV co-views.
- Source: https://developers.google.com/youtube/data/revision_history
- API policy: https://developers.google.com/youtube/terms/developer-policies

## Packaging tests

Check [YouTube Studio eligibility](https://support.google.com/youtube/answer/13861714?hl=en) before proposing up to three titles, thumbnails, or combinations. Studio requires a computer and advanced features. Exclude Shorts, scheduled live streams, and active Premieres. Check content restrictions and eligibility again for archives. Assess watch time share and preserve Studio's result, including similar performance or an inconclusive test.
