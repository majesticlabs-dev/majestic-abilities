# Complexity review

1. Trace a representative request or render to the repeated work. Name the input sizes, how often the path runs, and the cost that grows with them.
2. Count scans, renders, queries, or network calls at two realistic input sizes when possible. Check what runs inside each iteration. A nested loop over a fixed set of fields can still be linear.
3. Compare the smallest viable change with the current path. Give the expected time, space, or round-trip cost and identify which figures are estimates.
4. Check the behavior that could change. An index must preserve key equality, first versus last match, duplicates, and order. Batching must preserve tenant filters, permissions, pagination, missing records, and partial failures. Cached render data must refresh when its inputs change.
5. Report the highest-impact finding with its call site, evidence, tradeoff, and a regression check. For an authorized fix, repeat the same workload and compare both results and cost.
