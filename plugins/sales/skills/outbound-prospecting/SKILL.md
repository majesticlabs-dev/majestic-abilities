---
name: outbound-prospecting
description: Write, review, or diagnose cold outreach by email, phone, or LinkedIn. Use when the user asks for a cold email or prospecting sequence, wants to contact a purchased or scraped list, or needs to improve cold outreach reply rates.
---

# Outbound Prospecting

## Boundary

Own sequence architecture, personalization, response handling, and diagnosis. Do not evade channel or jurisdiction rules, fabricate personalization or proof, or optimize opens as the primary outcome. If contact eligibility cannot be verified, do not produce an executable sequence.

## Required Inputs

- Target account and buyer criteria
- Verified problem, offer, proof, and permitted claims
- Channels, list source, target jurisdictions, and lawful contact basis
- Applicable consent, suppression, do-not-call, identification, and platform requirements
- Current sequence, volume, reply, positive-reply, meeting, show, and conversion data

## Workflow

1. Verify list provenance and channel eligibility for each target jurisdiction, including suppression, do-not-call, sender identification, and platform status. Stop and escalate legal uncertainty to qualified counsel before writing executable outreach. Read [sender-rules.md](references/sender-rules.md) for email, phone and LinkedIn constraints.
2. Choose a single goal and one primary response action.
3. Map a short sequence where each touch adds a distinct reason to respond.
4. Set personalization depth by account value and available verified evidence.
5. Write channel-appropriate touches without pretending a template variable is known.
6. Define positive, objection, not-now, unsubscribe, and no-response branches.
7. Diagnose from reply, positive-reply, meeting, and downstream quality. Treat opens as directional only.
8. Run one-variable tests with a decision date and guardrail metric.

## Output

1. **Target and sequence hypothesis**
2. **Touch-by-touch sequence with response branches**
3. **Evidence and personalization fields**
4. **Measurement and test plan**

## Quality Gate

- Every claim is supported or qualified.
- Eligibility and list provenance are verified before execution.
- The sequence stops on reply, opt-out, do-not-call status, or suppression.
- No fixed cadence or benchmark is presented as universally optimal.
- Open-rate distortion from mail privacy is acknowledged.

## Reference

Read [benchmark-safety.md](references/benchmark-safety.md) before using external performance ranges.
