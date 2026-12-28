# Empirical investigation

Use this procedure to decide whether to adopt a proposal while the choice is open. A recommendation leaves implementation and rollout decisions with the user.

1. **Define the claim.** Name the proposal, the best alternative or current behavior, and the outcome that matters. Check the project's stated goals, adopted design principles, and user constraints. Cite the applicable sources. Keep inferred preferences and proposed rules separate from requirements.
2. **Set the decision rule before testing.** State the expected difference and a credible competing explanation. Say what observation would change the recommendation. Define the baseline, comparison conditions, success measure, and guardrails. Use supported thresholds only. If the decision depends on an unknown threshold, report the tradeoff.
3. **Inspect existing evidence first.** Check relevant records, tests, or observations for comparable inputs and conditions. Look for contradictory results. Stop if the evidence settles the question. A component benchmark alone cannot establish an end-to-end gain.
4. **Run the smallest authorized check.** If the question remains open and testing is in scope, use a read-only observation or an isolated, disposable comparison. Hold other conditions constant and repeat noisy measurements. For critique or planning only, or when access, permission, or representative inputs are missing, describe the proposed check and mark it `Not run`.
5. **Report what happened.** Give the evidence source or reproducible procedure, inputs, conditions, baseline and candidate results, and any limitations. Separate observed facts from interpretation and unrun tests. Identify the smallest remaining observation that could change the answer.

For a standalone investigation, give one recommendation about the proposal as tested. A verified violation of a binding constraint settles the choice even if other measurements are missing.

| Recommendation | Evidence |
| --- | --- |
| `Adopt` | The comparison supports the intended outcome and the required guardrails hold. |
| `Reject` | The evidence rules out the required improvement or shows a binding constraint was violated. |
| `Inconclusive` | The available evidence cannot distinguish the options, establish the outcome, or verify a required guardrail. |

For example, suppose a proposed parser should shorten invoice reconciliation while accounting for every source row. Replay the same file containing valid and malformed rows through both importers. Compare elapsed time through reconciliation and match each source row to exactly one import or reported error. A silently dropped row warrants `Reject` even if parsing is faster. Parser timings alone leave the reconciliation claim `Inconclusive`.
