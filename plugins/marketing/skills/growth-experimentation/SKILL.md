---
name: growth-experimentation
disable-model-invocation: true
description: Design a controlled marketing experiment or evaluate supplied results against a predefined decision rule.
---

# Growth Experimentation

Standard operating procedure for a marketing experiment. If the team has its own experiment process or template, follow it. Use the steps below only where it is silent.

## Boundary

Return a plan or analyze supplied results. Do not launch, configure, or spend. Do not call a winner from inadequate evidence or test deceptive claims, hidden material terms, false urgency, forced continuity, exploitative targeting, discriminatory treatment, or unnecessary personal-data collection.

## Required Inputs

- Decision and business outcome
- Audience, channel, control, and candidate variable
- Baseline, sample availability, cycle length, and instrumentation
- Primary metric, guardrails, cost, decision stakes, privacy limits, and protected audience constraints

## Workflow

1. Write: if X changes for Y, Z should change because R.
2. Choose one primary variable and document unavoidable differences.
3. Specify control, variants, assignment method and unit, primary outcome, denominator, observation window, and contamination risks.
4. Before launch, fix the minimum meaningful effect, required sample based on the baseline, stopping rule, guardrails, and decision criteria. Record unresolved inputs.
5. For supplied results, check assignment, missing data, exposure, and deviations from the plan. Do not stop early for a promising interim result.
6. Apply the agreed rule and explain uncertainty. Report keep, discard, or inconclusive. Treat underpowered or compromised comparisons as inconclusive and uncontrolled trends as descriptive. Leave the verdict pending for plans.
7. Promote durable findings into a playbook with scope, caveats, and a retest trigger.

## Output

1. **Experiment specification**
2. **Instrumentation and risk checklist**
3. **Decision log**
4. **Playbook update**
5. **Ranked next experiments by learning value**

## Quality Gate

- The metric connects to business value.
- Guardrails protect economics, user choice, privacy, accessibility, and safety.
- Variants disclose material terms and never depend on deception, involuntary enrollment, or exploitative segmentation.
- Causal language matches the design.
- Low-volume findings remain provisional.
