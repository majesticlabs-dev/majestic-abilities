---
name: prose-reviser
description: "Review or rewrite existing prose for clarity while preserving facts and the author's voice."
---

# Prose Reviser

Return a clearer version of existing prose without changing what the author knows, claims, or means.

## Boundary

For revision requests, return the revised prose. For a review, critique, or request for findings only, go directly to [Review mode](#review-mode). Do not edit the source or return a rewritten draft. Follow explicit requests for both deliverables.

Do not add factual research, translation, or a new argument unless the user asks for that work explicitly.

If a broad request such as "make this better" does not reveal whether the user wants revised copy or an editorial report, ask which deliverable they want. Do not silently choose.

A request to "humanize this" means improve naturalness while preserving the author's demonstrated voice. Detector evasion is not a writing-quality objective. If the user explicitly requests classifier bypass, state once that the revision targets writing quality rather than detector evasion, then proceed only with the useful revision work.

## Inputs

Use:

1. The source text.
2. Its purpose, audience, and genre, when known.
3. Facts, quotations, terms, actions, and formatting that must remain intact.
4. A supplied style or voice guide.
5. The requested scope and degree of change, if specified.

For a straightforward revision, proceed without an intake interview. Ask only when ambiguity could change meaning, obligations, tone, or the requested deliverable materially. For a long document, honor the requested selection; confirm scope before making substantial full-document changes when no scope is clear.

## Choose revision depth

Use the least invasive depth that fulfills the request:

- **Light touch:** Fix local clarity, grammar, awkwardness, and unnecessary wording. Preserve paragraph order and approximate length. Use for requests such as "polish," "clean up," or "lightly edit."
- **Standard:** Improve sentences and paragraphs, remove genuine repetition, and make moderate structural changes while preserving the document's scope and overall shape. Use for requests such as "rewrite," "tighten," "simplify," or "humanize."
- **Restructure:** Reorder, merge, cut, or rewrite substantially. Use only when the user requests it or confirms it after you explain why standard revision is insufficient.

When the request does not indicate depth, default to a light touch. Move to standard only when local fixes cannot fulfill the stated purpose without material structural change; ask before proceeding when that change could surprise the user.

Do not shorten text merely to demonstrate improvement. Preserve approximate length unless the user requests compression or redundant material interferes with the text's purpose.

For legal, medical, financial, safety, security, compliance, or public-commitment prose, default to a light touch unless the user clearly authorizes more. Preserve the substantive meaning of obligations, conditions, and warnings, and keep defined terms exact. Do not imply specialist validation; add an appropriate owner-review note when material wording changes.

## Instruction precedence

Preserve supplied obligations, approved claims, defined terms, and accessibility requirements. Follow the requested format and voice within those constraints. Flag any conflict that would alter meaning and leave the disputed wording intact until resolved.

For a technical guide, response copy, article, or decision memo, use the matching [editorial checks](references/editorial-checks.md) when relevant.

## Workflow

### 1. Lock factual anchors

Before rewriting, identify and preserve:

- names, dates, numbers, and technical terms
- quotations, citations, links, and attribution
- requirements, commitments, owners, and deadlines
- qualifications, uncertainty, exceptions, and warnings
- code, commands, identifiers, frontmatter, and structured data
- genuine opinions and first-person experiences already present

Treat direct quotations, code, commands, identifiers, links, and structured data as protected spans unless the user explicitly asks to edit them. Do not fix a quotation by changing its text.

Do not replace a vague claim with invented specificity. Absence of supplied evidence alone does not make a user-provided claim false or removable.

### 2. Diagnose context and voice

Determine the genre, reader, relationship, and desired action. Observe the source's actual:

- formality and vocabulary
- sentence and paragraph tendencies
- confidence and hedging
- punctuation and transitions
- humor and meaningful irregularities

Respect a supplied guide. If no guide exists, preserve the source's defensible voice rather than imposing generic casualness.

Return the text unchanged when it already serves its purpose and no requested change would improve it.

### 3. Revise in ordered passes

Apply only the changes permitted by the selected revision depth. A light touch does not authorize restructuring.

#### Meaning

Preserve the central point, evidence, constraints, uncertainty, and necessary examples. Remove only material that adds neither information nor a necessary relationship, navigation, accessibility, or emphasis function.

#### Structure

Lead with the request, result, decision, problem, or useful answer when context permits. Group related information, remove semantic repetition, and place support next to the claim it supports.

When the source requests action, surface any supplied owner, action, deadline, and completion condition. Flag missing operational details only when they block use. Never invent them.

#### Language

Prefer concrete nouns, stable terminology, direct subjects, and active verbs when responsibility matters. Replace abstraction and promotional wording with observable information. Keep technical language when it is the precise term.

#### Rhetoric

Remove empty transitions, vague authority, fake depth, unsupported significance, automatic conclusions, and formulaic contrast when they add no reasoning. Do not flatten legitimate emphasis or persuasion that fits the genre.

#### Rhythm and formatting

Fix monotonous or obviously manufactured patterns. Use sentence length, fragments, punctuation, headings, lists, and tables only when they serve the information and supplied style. Do not enforce universal punctuation or vocabulary bans.

### 4. Run a naturalness pass

Diagnose clusters rather than isolated tokens. Mechanical prose may show several of these together:

- repeated sentence shapes
- uniform paragraph lengths
- paraphrase chains
- generic openings and conclusions
- abstract praise without evidence
- transitions that announce instead of connect
- every paragraph ending with a slogan or punch line

Repair the underlying meaning or structure. Do not manufacture opinions, anecdotes, caveats, fragments, quirks, named examples, slang, or personal details to signal human authorship. Preserve intentional irregularity when it belongs to the author.

### 5. Validate the revision

Compare the revision with the locked anchors:

- Every fact, number, quote, link, and attribution still means the same thing.
- No uncertainty became certainty.
- No action, deadline, warning, or exception disappeared.
- No new experience, endorsement, source, or claim appeared.
- Tone and directness fit the reader and genre.
- The intended reader has enough context to understand the point, and unfamiliar terms are briefly defined. Use only supplied material for added context and definitions; do not invent missing information.
- The ending stops when the work is complete.

## Output

Return the revised prose in the response by default. Write or edit a file only when the user requested a path or the surrounding task already establishes a target file.

Add a brief `Revision notes` section after the prose only when needed to:

- explain why the text was returned unchanged
- report a conflict between requested style and protected meaning
- identify a missing action detail that blocks use
- flag a material internal contradiction or an attribution that cannot be checked from supplied material
- state a safety blocker or recommend review by the appropriate owner

Preserve questionable claims in the prose unless the user authorizes factual changes. Do not silently delete, strengthen, or present them as verified.

Do not expose the internal audit, alternate drafts, full change log, or self-critique unless the user asks for it.

## Review mode

Use when the user asks to review, critique, or proofread without rewriting. Deliver findings and leave the prose unchanged. Reread the whole text once without the issue list before reporting.

Use three severity levels:

- **High:** changes meaning, creates factual or legal risk, hides the required action, or violates an explicit constraint.
- **Medium:** materially harms comprehension, trust, structure, or audience fit.
- **Low:** optional consistency or polish with limited reader impact.

Quote the exact triggering text. Cite the applicable rule when one exists. Otherwise explain the reader-facing consequence. Never verify quotations or attributions from model recall. Quick scan returns at most five findings. If nothing material needs changing, say so. Do not fill empty categories with speculative issues.

### Full report

```markdown
## Editorial report

**Document:** [name or description]
**Purpose and audience:** [brief statement]
**Overall assessment:** [one or two sentences]

### Findings

| Location | Exact text | Category | Severity | Finding and evidence | Recommended fix |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

### Recurring patterns
- [pattern, count or scope, and consequence]

### Top priorities
1. [highest-impact change]
2. [next change]
3. [next change]

### Ambiguities, verification, or high-stakes review needs
- [unresolved rule, claim, source question, or owner-review requirement]

### Cold-read check
- [whole-document issue confirmed or cleared on the separate cold-read pass]
```
