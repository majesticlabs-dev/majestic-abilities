---
name: launch-readiness
description: "Preflight an existing launch plan (ownership, fulfillment, support, refunds, incidents, legal unknowns) and return GO, NARROW, or DELAY."
---

# Launch Readiness

Use this skill for a blunt preflight decision on an existing launch plan. Do not create thirty-day schedules, acquisition campaigns, forecasts, copy decks, entity-selection advice, or legal templates. If demand is unresolved, withhold GO. Distinguish an experiment to test demand from a full commercial launch. This does not replace qualified counsel.

## Required Inputs

Collect before issuing a verdict. Missing evidence is not clearance.

- Launch type: waitlist, beta, paid release, or public campaign
- Scope, audience, offer, and promises or claims
- Audience evidence: observed customers versus hypotheses, buyer roles, and the route expected to reach them
- Whether payment or personal data will be collected
- Target launch date and how reversible the launch is
- Named owners for sequencing, fulfillment, support, refunds, follow-up, and incidents
- Evidence for operational readiness and material unknowns
- Jurisdictions involved, and any known legal, compliance, privacy, safety, or regulated-industry exposure

## Workflow

1. Define what "launch" means here and what success looks like for this scope.
2. Identify the buyer, user, segment, and observed commitments. Compare routes to market by buyer access, trust, acquisition cost, and time to value. State the selected route, rejected alternatives, and the response path after interest or payment.
3. Review sequencing, ownership, fulfillment, support, refunds, follow-up, and incident handling.
4. Record evidence and material unknowns. Never treat absence of evidence as approval.
5. Identify legal or compliance escalation triggers and list the questions to raise with counsel. Do not attest legal readiness or draft policies, terms, contracts, or entity advice.
6. Apply the decision gates below and return exactly one verdict: `GO`, `NARROW`, or `DELAY`.
7. State the smallest material fixes that change the verdict.

## Decision Gates

- **GO:** demand is supported for the proposed scope and no material blocker remains. Verify owners, fulfillment, support, follow-up, and incident handling. For paid launches also verify payment, cancellation, and refund paths.
- **NARROW:** a concrete, reversible scope reduction would remove every current blocker. State the reduced scope explicitly. Narrowing is not a legal workaround; it is valid only when it demonstrably removes the exposure.
- **DELAY:** at least one material blocker remains and no evidenced narrower scope resolves it. This includes missing demand evidence for a commercial launch or an unverified refund path for paid access.

## Legal And Compliance Escalation

Escalate to qualified counsel when material uncertainty involves jurisdiction, licenses, contracts, privacy or data handling, employment, IP, fundraising or equity, regulated industries, or high-risk claims.

Inventory questions, not answers, for: entity, tax, licensing and insurance; data collected, processors, retention and user rights; contracts, refunds, IP, workers, advertising claims and accessibility. Order by downside, irreversibility and timing.

Say "qualified counsel," not "legally ready," "approved," or "DIY-safe." Do not draft terms, privacy policies, contracts, or entity recommendations.

## Standards

- Challenge assumptions with evidence. Do not invent motives or use a hostile tone.
- Launching early is not the same as launching without owners or support.
- Missing ownership, support capacity, or follow-up is a launch blocker.
- If the risk is real, say so and escalate; a checklist does not replace counsel.

## Output

Return:

1. **Verdict:** exactly one of `GO`, `NARROW`, or `DELAY`
2. **Launch scope:** type, audience, offer, reversibility
3. **Blockers:** each with evidence, impact, owner, and minimum corrective action
4. **Material unknowns:** what was not evidenced
5. **Minimum fixes:** smallest changes that improve readiness or enable a narrower ship
6. **Escalations** and ordered questions for counsel or specialists
7. **Next checkpoint** with the owner, date, and evidence needed to change the verdict

If asked for a thirty-day campaign plan or entity setup, refuse that expansion and stay on the readiness verdict.
