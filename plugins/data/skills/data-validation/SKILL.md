---
name: data-validation
description: "Define executable data contracts, schema evolution, quarantine rules, quality gates and alerts, or investigate statistical anomalies and drift in records, DataFrames and warehouse models."
---

# Data Validation

Turn data expectations into executable checks with explicit failure behavior. Validation should protect a boundary, not merely produce a report.

## Inputs

Establish:

1. Boundary being validated.
2. Declared grain and keys.
3. Required schema and semantic rules.
4. Allowed coercions and schema changes.
5. Batch, record, or table-level failure policy.
6. Evidence and retention requirements for rejected data.
7. Consumer tolerance for partial delivery.

## Workflow

### 1. Write the contract independently of tools

Define:

- required, optional, and forbidden fields
- physical and semantic types
- nullability
- uniqueness and grain
- allowed categories and ranges
- cross-field rules
- referential requirements
- temporal ordering
- schema version and compatibility policy

Do not infer permanent contracts from one sample without domain confirmation.

### 2. Place checks at boundaries

Choose where each invariant is cheapest to diagnose and safest to enforce:

- record ingress
- batch ingestion
- post-normalization
- pre-load
- warehouse model
- publication

Validate raw shape before transformation and business meaning after normalization.

### 3. Choose the smallest implementation

Use [framework-selection.md](references/framework-selection.md).

Prefer:

- language assertions or SQL for a few local invariants
- Pydantic for record and message boundaries
- Pandera for DataFrame-like schemas and checks
- Great Expectations when durable validation runs and shared artifacts justify it
- dbt data tests for warehouse model assertions

Do not add a framework when setup is larger than the contract.

### 4. Make failure semantics explicit

For every check, choose:

- block the entire batch
- quarantine invalid records
- publish with degraded status
- warn and continue
- retry after a transient dependency failure

State severity, owner, evidence retained, and replay behavior. Never silently drop invalid records.

For drift or unusual observations, follow the [anomaly review](references/anomaly-review.md). Keep flags separate from deterministic failures. Preserve the original records.

### 5. Control coercion

Document accepted conversions such as string to date or integer widening. Reject ambiguous conversions such as locale-unknown dates or lossy numeric casts.

Report a redacted example, attempted conversion and error. Validation and normalization must not collapse into invisible mutation.

### 6. Handle schema evolution

Classify changes:

- additive compatible field
- required-field addition
- removal
- rename
- type widening
- type narrowing
- semantic or unit change
- grain or key change

Version contracts when consumers need transition time. A syntactically compatible change can still be semantically breaking.

### 7. Return actionable results

Each failed check should include:

- rule identifier and version
- boundary and dataset
- severity
- failed count and evaluated count
- representative failures with sensitive values redacted
- affected partition or cursor range
- owner and next action

Cap samples without hiding total failure counts.

### 8. Test the validators

Test valid, invalid, null, boundary, malformed, and schema-change cases. Verify quarantine, batch blocking, and replay behavior, not just rule predicates.

### 9. Operate the checks

Derive thresholds from:

- explicit business requirements
- observed normal ranges
- seasonality and calendar effects
- downstream tolerance
- historical incidents

Document warning, blocking, and unknown states. Do not hard-code conventional values such as 95 percent completeness without justification.

Every alert must define:

- condition and evaluation window
- severity
- affected consumers
- owner and escalation path
- deduplication or suppression
- investigation link or evidence
- recovery and backfill expectation

Prefer a small actionable alert set over a noisy comprehensive dashboard.

Do not let a composite score average away a failed critical invariant. Report:

- critical checks individually
- status by dimension, such as completeness, uniqueness, validity, and timeliness
- trends and exceptions
- unknown or unevaluable checks
- overall status based on explicit gating logic

A missing partition or zero denominator can make a rate unknown. Check delivery separately. Define whether an unevaluable critical rule holds publication or requires an explicit exception. Never count unknowns as passes.

For incidents, identify affected partitions and consumers, contain the bad publication, and verify corrected output against control totals before an authorized replay. Record the owner, recovery evidence and prevention step.

## Output

```markdown
# Data Validation Contract

## Boundary and Grain
...

## Rules
| ID | Boundary | Invariant | Severity | Failure behavior | Owner |
| --- | --- | --- | --- | --- | --- |

## Coercion Policy
- ...

## Schema Evolution Policy
- ...

## Validation Result Schema
- ...

## Validator Tests
- ...

## Thresholds, Alerts, and Gates
- ...
```

## Quality Gate

- Every rule protects a named boundary and consumer need.
- Grain, keys, and null semantics are explicit.
- Failure and quarantine behavior is testable.
- Coercions are deliberate and non-lossy.
- Schema evolution covers semantic changes.
- Error evidence is actionable and privacy-safe.
- Thresholds have a stated reason, and alerts name an owner and affected consumers.
