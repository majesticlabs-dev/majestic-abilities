---
name: benchmark-optimization
description: "Optimize one benchmark metric through repeated trials within a budget. Use for goals like reducing latency or bundle size while preserving behavior."
---

# Benchmark Optimization

Use this loop when the user wants changes and a repeatable measurement can distinguish candidates. For a request to measure, profile, or explain a result, report the evidence without starting an optimization run.

## Define the experiment

1. **Choose the score.** Record the exact command, workload, output field, unit, direction, and target if supplied. If several metrics matter, identify the primary one and treat the others as constraints. Resolve any tradeoff that would change which result wins.
2. **Bound the work.** Establish the editable paths, behavior that must hold, correctness checks, and time or trial budget. Set a cutoff for a stalled trial and reserve room for final verification. Resolve missing material limits before starting the loop.
3. **Measure the starting point.** Use an isolated copy of the intended starting state. Record its revision and any relevant local changes. Run the correctness checks and the benchmark. Keep the scorer, tests, inputs, environment, and measurement procedure fixed across candidates. Record the build settings and vary only those explicitly in scope. Stop if the baseline is invalid or the score cannot be reproduced.

For variable timings, measure the baseline repeatedly to establish normal variation. Choose the summary statistic and what counts as a meaningful change before comparing trials. Use the same warm-up and sampling procedure each time. A deterministic byte count needs no timing protocol.

## Compare candidates

1. **Start from the best verified state.** Pick one hypothesis supported by the profile, source, or prior trials. Record what will change and why it should move the score.
2. **Test one change.** Rebuild as needed, verify the measured artifact contains the change, run the relevant behavior checks, then measure with the original command. A failed check, timeout, crash, or missing value cannot win.
3. **Compare with the current best.** Keep a reproducible improvement only if all constraints hold. For a noisy result, alternate the candidate and current best under matched conditions. Mark the result inconclusive if the effect cannot be distinguished from normal variation. Keep the incumbent on a tie.
4. **Record the trial.** Include the starting candidate, hypothesis, measurements with units, elapsed time, check results, decision, and reason. Preserve each winning patch. For a rejected or inconclusive trial, undo only that trial's edits before continuing.

For example, a smaller bundle that drops a supported export fails the behavior check. Record the lost export as the reason for rejection even if the size target was met.

## Finish

Stop trials when the target is reached, the remaining budget is needed for verification, or no in-scope hypothesis remains. Run the required project checks and remeasure the winning change against the original baseline. If it fails verification, fall back to the last verified candidate within budget. Never report an unconfirmed win.

Return the verified change or an explicit no-improvement result, the baseline and final score with units and delta, the trial log, the reproduction command, and the reason for stopping. Identify any checks left unrun. Keep trial artifacts separate from the deliverable unless requested.
