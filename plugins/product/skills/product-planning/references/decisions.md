# Product decision procedures

Use the requested section on its own. Start with the decision, segment, owner, and time horizon. Separate evidence from assumptions.

## Choose a north star metric

1. Compare candidate measures of delivered customer value for sensitivity, controllability, and gaming risk. Identify the behavior each could reward unintentionally.
2. Define the chosen measure with a formula, eligibility rules, window, source, baseline, owner, and review cadence. Show the inputs the team can influence.
3. Set a target range and guardrails for quality, economics, and harm to individual segments. Record what would prompt reconsideration.

## Map project goals to subsystems

1. **Define success for the project.** Link the agreed goal and identify who benefits, what should change, and by when. Label any goal awaiting agreement as `Proposed`.
2. **Trace each subsystem's contribution.** Map each relevant subsystem to a measure it can influence. Explain how a change in that measure could improve the project outcome and what evidence would challenge the link. Label untested links as hypotheses.
3. **Make the comparison reproducible.** For each measure, give its definition and units, eligible population, data source, baseline period and value, comparison window, owner, and supported target or direction. Mark missing values as unknown and say how to collect them.
4. **Check for a misleading local win.** Pair each measure with a guardrail and a condition for revisiting the goal. Return the project outcome and one row per subsystem. Flag any local improvement that breaches a guardrail or leaves the overall result uncertain.

For example, measure median minutes from invoice upload to reconciliation. Lower parser time per file helps only if parsing delays reconciliation. Compare similar file sizes and track unfinished imports separately so missing rows cannot make the median look better. Require every source row to appear once as imported or flagged for review.

## Diagnose retention

1. Define activation and return events by workflow. Compare cohorts over equal observation windows. Exclude cohorts too young to observe the outcome.
2. Divide retained accounts by starting accounts. For gross revenue retention subtract churn and contraction from starting recurring revenue, then divide by starting revenue. For net retention include expansion from that same cohort. Exclude new customers and flag zero denominators as undefined.
3. Check whether proposed warning signals precede losses. Separate billing failures from product or service gaps. Assign each intervention a trigger, owner, suppression rule, exit, and comparison group before automating it.

## Evaluate pricing

1. Select a billing unit the buyer can predict. Compare tier limits, upgrade paths, and cost to serve by segment. Record competitor sources, date, billing interval, discounts, and included usage before comparing offers.
2. Separate completed purchases and lost deals from stated willingness to pay. Model lower, current, and higher prices with conversion, migration, retention, expansion, and support cost ranges.
3. Identify the assumption that changes the recommendation. Specify grandfathering, communication, measurement, and rollback before any approved rollout.

## Align a decision

1. Record the decision, authority, evidence, disputed claims, constraints, and options including no change. Mark unknowns explicitly. Silence does not establish agreement.
2. Identify the smallest missing fact or tradeoff blocking a decision. Assign an owner and deadline for resolving it.
3. Record the decision, dissent, commitments, and conditions for reopening it.

## Rehearse a stakeholder conversation

1. Agree on the goal, stakeholder role, known constraints, and stopping point. Treat inferred concerns as hypotheses.
2. Play one exchange at a time. Let the user respond and stop on request.
3. Debrief specific words and possible interpretations. Suggest a clearer phrase, a real question to verify the assumption, and the next conversation. A simulation cannot establish consent.
