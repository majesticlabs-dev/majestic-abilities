# Review an anomaly or drift alert

1. Define the decision, metric, grain, expected delay and cost of a missed or false alert. Check missing partitions, unit changes, duplicates, time zones and schema revisions first. Keep missing data distinct from measured zero.
2. Choose comparable peers or prior periods. Account for seasonality, holidays and changes in population. Exclude the observation being scored and all later observations from a historical baseline.
3. Start with interpretable bounds, such as historical quantiles or seasonal residuals. Report insufficient history or zero dispersion explicitly. Do not divide by zero or silently score these cases as normal.
4. Backtest on later periods with known incidents held out of calibration. Report alert volume, detection delay, and precision and recall when labels support them. Choose thresholds against review capacity and impact.
5. Return the observed value, baseline, deviation, affected segment, likely cause, evidence gaps and owner. Distinguish bad data, expected events, valid changes and baseline failures. Leave unexplained cases open.

A flag alone does not justify deleting or rewriting rows. Apply the agreed contract and incident policy separately.
