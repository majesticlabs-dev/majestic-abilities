---
name: retrospective
description: "Assess whether a past decision was sound given what was known at the time, even if it turned out badly. Use for “Did we make the right call?”, decision retrospectives, completed project reviews, and lessons learned."
---

# Retrospective

Learn from a decision or finished work without rewarding luck, punishing bad luck, or rewriting history around the result.

## Boundary

Choose the question the user is asking.

- To judge a past choice, use [Decision review](#decision-review), even if the wider project is still running. Judge the process from the evidence available then. Mark pending outcomes as unknown.
- To extract practices from completed work, use [Completed work](#completed-work), even when that work included a decision.
- If both are requested, report the decision verdict and execution lessons separately.

Use pre-decision analysis for choices that remain open. For either review, cite dated records and distinguish recollections, inferences, and unknowns. Avoid assigning blame or motives. Return the review in the conversation. Write files or edit instructions only when the user asks for that change.

## Completed work

1. Record scope, expected results, actions, constraints, changes, and evidence of what happened. Compare the intended outcome with measurements or feedback, including unexpected successes and recoveries.
2. Separate execution, outside changes, and chance. Name competing explanations where the evidence cannot establish cause. Withhold causal lessons when evidence is missing.
3. For each supported practice, state what to repeat, change, stop, or measure next time. Cite the evidence, plausible mechanism, specific trigger, and conditions under which the lesson would be unsafe to reuse.
4. Return the comparison, practices, and unresolved questions. State when no change is justified. Omit the decision verdict for this mode.

## Decision review

### Required Inputs

Collect:

- decision, date, owner, authority, and affected stakeholders
- objective, decision criteria, constraints, and deadline
- options considered, including delay or no action where credible
- evidence and assumptions available at the time
- expected outcomes, risks, and confidence stated at the time
- decision process, dissent, communication, and planned review point
- actual outcome if known and material changes after the decision

Keep contemporaneous records distinct from later recollection.

### 1. Reconstruct the decision-time record

Before using the outcome to judge the process, document what was available at the time:

- facts and source quality
- unknowns
- forecasts and confidence
- constraints and time pressure
- credible alternatives
- stakeholder input and unresolved dissent

If the outcome is already known, actively check for hindsight edits such as “we always knew” or “it was obvious.” Prefer dated artifacts over memory.

### 2. Restate the decision model

Write the expected chain:

```text
chosen action -> expected mechanism -> expected outcome
```

Record the criteria used, assumptions required, rejected alternatives, anticipated downside, and conditions that would trigger review or reversal.

### 3. Audit the process

Assess:

- whether the problem and objective were framed correctly
- whether alternatives were materially different and honestly compared
- whether evidence quality matched the stakes
- whether relevant base rates or prior cases were considered
- whether authority and consultation were appropriate
- whether incentives, dissent, and inconvenient evidence were visible
- whether speed matched reversibility, cost of delay, and blast radius
- whether the decision and rationale were communicated clearly
- whether monitoring, rollback, and a review date existed when needed

Mark unsupported dimensions `Unknown` rather than failing them automatically.

### 4. Examine the outcome separately

If results are pending, identify what to track and when to revisit the decision. Otherwise separate:

- effects plausibly caused by the decision or actions
- execution quality
- external changes
- randomness or favorable timing
- indicators that were missing or misread

Do not claim causation merely because the outcome followed the decision or action.

### 5. Compare expectation with reality

Where evidence permits, identify calibration errors, omitted alternatives, assumptions that failed, signals that deserved more or less weight, and outcomes the original process could not reasonably have predicted.

Use counterfactuals cautiously. A plausible alternative outcome is not evidence that the alternative would have performed better.

### 6. Update future practice

Convert each material lesson into one of:

- changed decision rule
- evidence to collect earlier
- stakeholder or authority change
- reversible test
- monitoring or review trigger
- communication change
- no change, when the process was sound and the result was ordinary uncertainty

Name where the new rule should apply and where it should not.

### Verdict

Use one:

- **Sound process:** evidence supports the process despite the outcome.
- **Sound with gaps:** the process was defensible but had correctable weaknesses.
- **Weak process:** material avoidable defects undermined the decision quality.
- **Unverifiable:** the available record cannot support a responsible process verdict.

### Output

1. **Decision and evidence boundary**
2. **Decision-time model**
3. **Process findings** with evidence and impact
4. **Outcome analysis** separated from process quality
5. **Expectation versus reality**
6. **Updated decision rules and review triggers**
7. **Verdict and remaining unknowns**

Return up to five material findings and up to three changed decision rules. Zero findings or rule changes is valid when the evidence supports no change. Do not reproduce the full chronology unless it is needed to establish causation or the user requests it.
