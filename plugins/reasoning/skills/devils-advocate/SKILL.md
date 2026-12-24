---
name: devils-advocate
description: "Challenge a decision or plan before commitment: grill the user on open choices, argue against the preferred option, or run a premortem on a chosen plan."
---

# Devil's Advocate

Challenge the preferred option honestly before commitment. The goal is a stronger decision, not performative disagreement.

## Boundary

Use this skill before commitment, when choosing or executing poorly has meaningful cost or lock-in.

- When a concrete plan is already chosen, use Premortem Mode below.
- Do not use it to check whether a finished analysis follows from its evidence.
- Skip this workflow for mechanical work or decisions that can no longer change. Do not reopen a choice the user has closed; a premortem on it is still in scope.

## Inputs

Identify:

1. The decision being made and the outcome it must achieve, stated apart from the proposed method.
2. The currently preferred option and why it is attractive.
3. Credible alternatives.
4. Constraints, evidence, and irreversible costs.
5. The decision deadline and ability to reverse course.

Mark missing facts rather than silently filling them in.

## Interactive Grilling Mode

Use this mode when the user explicitly asks to be grilled or when unresolved decisions prevent an honest pressure test.

1. Inspect supplied artifacts and available sources for discoverable facts. Do not ask the user to retrieve evidence the agent can inspect. Mark facts that cannot be verified as `Unknown`.
2. Run a blindspot pass over relevant source, documentation, tests, documented limits, and known failure modes. Report only findings that could change the choice, and name the cheapest way to resolve each unverified risk.
3. Map the material decisions and their dependencies. Treat a question as ready only when its prerequisite decisions are settled.
4. When the decision depends on criteria the user can recognize but cannot specify, show contrasting prototypes, examples, or references. Convert the user's reactions into explicit decision criteria instead of asking abstract preference questions.
5. Ask the ready questions in rounds. Number each question, explain why it matters, and give a recommended answer with its main tradeoff. State low-risk defaults for veto instead of extending the interview.
6. Ask independent ready questions in the same round. Defer a question when its answer depends on another unsettled answer.
7. After each response, record settled decisions, revise the dependency map, and ask the next material round.
8. Stop when no material branch remains unresolved. Summarize the decision, assumptions, rejected alternatives, and remaining unknowns, then ask the user to confirm the shared understanding.

Stay direct but not hostile. Do not prolong the interview with remote edge cases or choices that cannot change the recommendation. If the request is only to grill the decision, do not implement or take external action before the user confirms the summary.

After confirmation, complete the pressure-test workflow below using the settled decisions and evidence.

## Workflow

### 1. State the commitment

Restate the preferred option, intended outcome, and strongest evidence supporting it.

### 2. Steel-man the opposition

Build the strongest case against the preferred option. Examine:

- unsupported assumptions
- edge cases and adoption failure
- operational and maintenance burden
- security, privacy, legal, or trust exposure
- opportunity cost
- incentives that could distort behavior
- dependency and lock-in risk
- conditions that make another option better

Include at least one non-obvious failure mode. Do not invent remote objections merely to lengthen the list.

### 3. Audit constraints

Classify each material constraint:

- **Limit:** physical, technical, or verified fact that no option can avoid
- **Binding:** user requirement, preference, legal duty, approval boundary, budget, or deadline. Keep it even when it is not a physical law.
- **Convention:** habit, analogy, or inherited practice with no evidence that it applies here

For each convention, ask what supports it and what would disprove it. Stop when another level of questioning would not change the decision. An analogy can suggest options but does not prove that an option works here.

When cost or effort drives the choice, compare the current cost with the floor set by its inputs. Count integration, reliability, maintenance, and switching costs; component savings do not prove finished-system savings.

### 4. Separate evidence from uncertainty

Classify each objection as:

- **Verified:** supported by available evidence
- **Plausible:** credible but not yet verified
- **Speculative:** possible but too weak to drive the decision

State what evidence would confirm or refute every material plausible objection.

### 5. Resolve the objections

For each verified or material plausible objection:

- defend the preferred option with evidence
- modify the approach
- add a reversible experiment, safeguard, monitor, or exit condition
- change the recommendation when the objection holds

Every mitigation must map to a specific objection.

### 6. Reassess the choice

Compare the revised preferred option with credible alternatives using the original constraints. Do not preserve the initial recommendation merely for consistency.

## Premortem Mode

Use this mode when the plan is chosen and specific enough to name its owner, affected people, intended outcome, and time horizon. Run these steps in place of the Inputs and Workflow above and the Output template and Quality Gate below. Save the report to a file only when the user asks.

1. Fix the frame: `It is [time horizon] from now. [Plan] failed.`
2. Write each failure as a mechanism and a consequence, independently, before combining them. Reject entries such as `poor execution`.
3. For each material failure, record the false assumption, an observable early warning, and what already reduces the risk.
4. Do not multiply likelihood and impact scores. Name the most likely failure, the most damaging, the hardest to detect, and any assumption they share.
5. Map each material failure to prevention, early detection, containment, rollback, or explicit acceptance, with an owner, a date, and the evidence that will show it is done.
6. End with three to seven checks that must pass before commitment, and stop conditions for risks that remain.

## Confidence Requests

Do not promise literal certainty for open-world decisions. When asked for complete confidence or every loophole:

1. Define what must be true for the decision to be acceptable.
2. List which conditions were verified.
3. Identify unresolved uncertainty.
4. Add monitoring or kill conditions where uncertainty cannot be removed.
5. Return `High`, `Medium`, or `Low` confidence with reasons.

## Output

```markdown
## Decision Pressure Test

### Preferred Option
[Option, intended outcome, and supporting evidence]

### Strongest Case Against It
| Objection | Status | Evidence needed | Consequence |
| --- | --- | --- | --- |

### Alternatives Favored Under These Conditions
- [Alternative]: [conditions]

### Resolution
- [Defended, modified, tested, or rejected objection]

### Verdict
[Keep, modify, test first, or reject]

### Assumptions and Exit Signals
- Assumption: ...
  Exit signal: ...

### Confidence
High | Medium | Low: [reason]
```

## Quality Gate

- The critique attacks the strongest version of the option.
- Material objections are evidence-labeled.
- Material constraints are classified as limit, binding, or convention.
- Cost claims include integration and operating costs, not only component costs.
- Opportunity cost and reversibility are explicit.
- Mitigations map to objections.
- The final recommendation is allowed to change.
