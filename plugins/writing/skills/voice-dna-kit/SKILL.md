---
name: voice-dna-kit
description: "Design or extract a reusable writing voice, analyze writing style with measured metrics, and draft or check prose against a voice profile."
---

# Voice DNA Kit

Build and use writing voice guidance backed by observed samples or explicit strategy.

## Modes

- **Capture:** preserve how a person or organization demonstrably writes, from real samples. Use the Capture sections below. Produce a compact operating guide backed by observed samples instead of aspirational adjectives.
- **Design:** define how an organization should sound. See [Design a new voice](#design-a-new-voice).
- **Apply:** draft or check prose against an existing profile. See [Apply a profile](#apply-a-profile).

When the user asks only for style analysis, see [Report only](#report-only).

## Capture inputs

Ask for:

1. Three to five representative samples from the same person or organization.
2. The contexts where the voice will be used.
3. Known phrases, structures, punctuation, or tones to avoid.
4. Any before-and-after edits that show what the owner changed.
5. One representative sample that can be reserved as a holdout, when the corpus is large enough.
6. The requested output location.

Use [sample-selection-guide.md](references/sample-selection-guide.md) to assess the corpus. Prefer writing created or substantially edited by the voice owner. State when AI-assisted or mixed-author samples weaken confidence.

## Capture deliverables

Create these files when the user requests a persisted kit:

- `voice-dna.md` with short, operational rules
- `style-dna.md` with measurements and supporting examples
- `banned-phrases.md` with generic and source-specific bans
- `voice-review-checklist.md` with final checks
- `voice-verification.md` with the comparison test and remaining mismatches
- `corpus-manifest.md` when provenance, collection, deduplication, exclusions, or holdout selection need a durable record

Place them in the user-selected directory. Do not assume a runtime-specific folder.

## Capture workflow

### 1. Select and label the corpus

Record the author, channel, audience, approximate date, provenance, approval status, and selection reason for each sample. Define the selection rule before collecting more material. Record discovered, retained, excluded, duplicate, and failed items when collection is involved.

Exclude quoted third-party text, boilerplate, transcripts the owner did not edit, and samples from a different voice or register. Keep provenance separate from prose so URLs, titles, and wrappers do not distort measurements.

If the corpus contains distinct registers, label them. Preserve one stable core and document the controlled differences. Reserve a representative holdout before extracting rules when enough material exists.

### 2. Extract clean prose

Remove navigation, metadata, signatures, code, URLs, quoted material, and repeated boilerplate. Keep paragraph boundaries and deliberate formatting where they carry style.

For exact duplicate detection, normalize a comparison copy without changing the analysis copy: normalize line endings, trim surrounding whitespace, and collapse repeated whitespace. Hash the normalized text and remove exact duplicates, including duplicated parent and child pages. Record what was removed. Do not use fuzzy deduplication to discard merely similar writing without review.

### 3. Measure before interpreting

Resolve [analyze-style.sh](scripts/analyze-style.sh) relative to this file and run it against the cleaned samples. Use its output as the initial `style-dna.md`. Save it only for a requested kit. The script counts each list item as a prose block. Run it separately per sample to compare registers, since multiple file arguments produce a pooled result.

Review the measurements manually. Sentence splitting and rhetorical-device detection are imperfect, so correct obvious parsing errors and attach examples to every important conclusion.

Measure at minimum:

- sentence and paragraph length
- short-sentence ratio
- punctuation frequency
- contractions and pronoun use
- hedging and confidence
- recurring openers, transitions, fragments, and landings
- vocabulary specificity and repeated terms

### 4. Extract operational rules

Use [voice-dna-template.md](references/voice-dna-template.md). Convert stable evidence into rules that can pass or fail review.

Separate:

- stable voice traits
- context-dependent tone dials
- measured tendencies
- strict bans
- uncertain observations that need more samples

Do not turn every observed quirk into a rule. Preserve patterns that recur or clearly carry identity.

### 5. Build the ban list

Start with [banned-ai-phrases.md](references/banned-ai-phrases.md), but keep only defaults relevant to the intended context. Add source-specific bans from rejected drafts, absent punctuation patterns, and repeated owner edits.

Concrete bans beat instructions such as "sound human."

### 6. Build the review checklist

Create checks for:

- banned patterns
- sentence and paragraph rhythm
- punctuation
- confidence and hedging
- vocabulary and specificity
- register selection
- factual and attribution integrity

### 7. Verify the kit

Run [voice-match-test.md](references/voice-match-test.md). Compare a baseline draft with a profile-guided draft against the reserved holdout, or against representative source samples when no defensible holdout is available.

Do not use the holdout to create or patch rules before the first comparison. Record where the guided draft moves closer, stays unchanged, or overfits. Distance or resemblance is a diagnostic, not proof of quality, truth, or authorship.

Patch the profile when a mismatch cannot be explained by an existing rule, then rerun once. Do not copy distinctive phrases from source samples merely to improve resemblance.

## Capture quality gate

The kit is ready when:

- every strong rule cites repeated evidence or a clear edit preference
- actual numbers or explicit unknowns support the style profile
- stable voice and contextual tone are separate
- bans are concrete and reviewable
- exact duplicates and exclusions are recorded when a manifest is warranted
- holdout validation is used when the corpus supports it, or its absence is disclosed
- the verification record states where the guided draft moved closer, stayed unchanged, or overfit
- the short guide is concise enough to load routinely
- corpus limitations are disclosed

## Design a new voice

Use when no representative samples exist or the organization wants to change how it sounds. Inputs: positioning, audiences, current and desired perception, three to five traits, constraints. Do not treat existing content as the desired voice. Flag unresolved positioning. Fill [brand-voice-guide.md](references/brand-voice-guide.md).

Save the result to the location requested by the user. If no location was requested, present the guide before creating a file.

### 1. Turn traits into observable behavior

Choose three to five traits. Define each trait with:

- what it means
- how it appears in writing
- what it does not mean
- one positive example
- one negative example

Reject unsupported adjective lists such as "bold, authentic, innovative." A useful trait must change a writing decision.

### 2. Define constants and tone dials

Document the characteristics that never change, then specify how tone shifts across contexts such as:

- marketing
- sales
- onboarding
- support
- incidents and errors
- product interfaces
- legal or policy communication

For each context, name the purpose, tone adjustment, evidence requirement, and prohibited behavior.

### 3. Set expression rules

Define concrete guidance for:

- vocabulary and terminology
- sentence and paragraph rhythm
- formality and contractions
- confidence and hedging
- humor and emotional warmth
- pronouns and audience address
- punctuation and formatting
- claims, proof, and specificity
- openings, transitions, and closings

Prefer enforceable rules over mood words.

### 4. Build calibration examples

Create paired off-voice and on-voice examples for at least three important contexts. Change only what the guide explains so reviewers can trace each revision to a rule.

Do not copy admired brands. Use them only to identify qualities or boundaries.

### 5. Test the guide

Draft three short messages with different stakes. Review whether:

- the same identity survives across contexts
- tone changes appropriately
- the output is distinguishable from generic category copy
- every correction maps to a written rule
- legal and factual constraints remain intact

Patch the guide where reviewers rely on taste that the guide does not encode.

### 6. Run owner-edit calibration

When a brand owner supplies an approved edit, compare it with the proposed draft and record:

- exact wording retained, removed, or replaced
- the audience or risk the edit addresses
- the candidate rule the edit suggests
- whether other approved examples support the same rule

One edit creates a candidate preference, not a universal rule. Promote it into the guide only when the owner confirms it or the pattern recurs across approved examples. Record contradictions instead of forcing consensus.

## Apply a profile

Use a supplied voice guide or `voice-dna.md`. If a measured comparison is needed, run [analyze-style.sh](scripts/analyze-style.sh) on the draft or supplied text. Mark unavailable measurements explicitly.

- **Draft:** write for meaning first. Return the draft, the register used, and remaining deviations.
- **Check:** do not rewrite. Return the register used and the deviations.

Do not invent facts, quotations, experiences, endorsements, or authorship to match the voice, and do not copy distinctive source wording.

Report only applicable constraints:

| Constraint | Target | Actual | Disposition |
| --- | --- | --- | --- |
| [profile rule or tendency] | [range, ban, or tendency] | [measured or observed result] | Fix, retain with reason, or not applicable |

Use `not applicable` when the draft is too short, the profile has no usable target, or the feature does not belong to the selected register. Use `retain with reason` when accuracy, readability, genre, or evidence justifies a deviation.

Handle zero targets explicitly:

- If the profile marks an item as prohibited, the allowed count is exactly zero.
- If a measured tendency happened to be zero but is not prohibited, report the new count instead of dividing by zero or declaring automatic failure.
- For nonzero targets, use ranges or tolerances appropriate to the draft length.

Do not calculate a single "voice accuracy" score. A weighted average creates false precision and can hide a serious violation.

## Report only

When the user asks only for analysis, return just the report. Save it as `style-dna.md` only if a file was requested. Include core metrics, sentence distribution, punctuation and paragraph profile, tone signals, signature devices with examples, structure, confidence. Label any metric the script does not print as estimated. Do not infer personality, demographics, identity, or intent.

Clean the samples as in Capture workflow step 2 and measure them with [analyze-style.sh](scripts/analyze-style.sh). For multiple samples, compare like with like and classify each feature as stable (recurs across representative samples), contextual dial (channel-bound), outlier, or provisional. Require two examples before calling a device recurring.
