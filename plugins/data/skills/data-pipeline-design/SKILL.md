---
name: data-pipeline-design
description: "Design, assess sources for, and test batch or incremental ETL, ELT, or CDC pipelines, including dbt incremental models and snapshots: grain, idempotency, recovery, and reconciliation."
---

# Data Pipeline Design

Choose the smallest pipeline shape that can be rerun, recovered, observed, and reconciled safely.

## Boundary

Use this skill to design a pipeline, assess an unfamiliar source, or plan the tests for an existing pipeline.

## Inputs

Establish:

1. Source and target systems.
2. Source and target grain.
3. Natural, primary, and deduplication keys.
4. Volume, cadence, latency, and retention.
5. Insert, update, delete, and late-arrival behavior.
6. Backfill and replay requirements.
7. Failure, cost, security, and compliance constraints.

## Workflow

### 0. Assess an unfamiliar source

Treat documentation as a claim to verify, not proof. Do not run unbounded queries against production.

Use bounded queries, representative partitions, or byte-limited file samples. Include:

- normal periods
- recent data
- known peak periods
- at least one boundary such as month end or daylight-saving transition when relevant

Record sampling filters and blind spots. A head-only sample cannot prove global uniqueness, distributions, or maximum lengths.

Measure relevant baselines without turning observations into permanent thresholds:

- missingness
- duplicate rate
- invalid categories or ranges
- referential coverage
- volume by partition
- freshness and latency
- distribution shifts across sampled periods

Explain known exceptions such as negative refunds or historically nullable fields.

Label each source fact as observed, declared, or inferred. Keep the grain separate from the extraction cursor and its tie-breaker, and record unknowns instead of guessing.

Record the findings with [source-assessment-template.md](references/source-assessment-template.md).

### 1. Write the pipeline contract

Define:

- source object and target object
- grain at every stage
- field mapping and semantic transformations
- cursor or change token
- target write behavior
- delete handling
- validation boundaries
- publication condition
- ownership and service level

Do not implement incrementality before identifying reliable change semantics.

### 2. Choose a load strategy

| Source behavior | Initial strategy |
| --- | --- |
| Small, stable, safely replaceable dataset | Full refresh with atomic publication |
| Reliable ordered cursor with updates | Incremental extraction with overlap and idempotent upsert |
| Durable ordered change log | CDC with offset management and delete handling |
| Immutable events | Append with deduplication and reconciliation |
| No trustworthy change signal | Full refresh or snapshot comparison |

Treat row-count thresholds as workload-specific, not universal constants.

### 3. Design reliability

Use [reliability-patterns.md](references/reliability-patterns.md). Specify:

- idempotency key
- checkpoint location and commit point
- transaction or atomic publication boundary
- retryable error classes
- bad-record path
- duplicate-delivery behavior
- partial-failure recovery
- structured run metadata

A file format does not provide transaction semantics by itself.

Never advance the checkpoint before durable target publication and required validation succeed.

### 4. Design incrementality and backfills

Use [incremental-loads.md](references/incremental-loads.md). Cover:

- overlap window
- timestamp tie-breaker
- late updates
- deletes and tombstones
- initial history load
- historical correction
- concurrent live loads
- replay isolation
- reconciliation after backfill

Build backfill behavior before relying on the ongoing schedule.

For dbt incremental models and snapshots, use the dbt section of [incremental-loads.md](references/incremental-loads.md).

### 5. Define transformation boundaries

Keep raw ingestion reproducible. Separate:

- raw preservation
- parsing and normalization
- validation and quarantine
- business transformation
- publication

Name each stage and its grain. Avoid destructive cleanup before raw evidence is retained.

### 6. Design PostgreSQL operations when relevant

Use [postgresql-patterns.md](references/postgresql-patterns.md) only for PostgreSQL targets or sources. Keep dialect-specific behavior out of the generic pipeline contract.

### 7. Add observability and reconciliation

Record per run:

- run and batch identifiers
- source cursor range
- extracted, accepted, rejected, inserted, updated, and deleted counts
- validation result
- checkpoint before and after
- duration, retries, and error class
- output partition or version

Define reconciliation equations and control totals. Row counts alone are rarely sufficient.

### 8. Plan rollback and recovery

State how to:

- retry a failed batch
- replay a cursor range
- replace a bad publication
- pause live loads during repair
- restore or compensate destructive writes
- resume without duplication

### 9. Verify

Map each behavior to a test layer:

| Behavior | Preferred test |
| --- | --- |
| Pure field transformation | Unit example or property test |
| Join and aggregation grain | Small table fixture with explicit expected output |
| Schema and semantic contract | Contract or validation test |
| Source and target integration | Integration test against realistic boundary |
| Incremental cursor and upsert | Multi-run stateful test |
| Backfill and replay | Historical range test plus reconciliation |
| Failure recovery | Fault injection and resume test |
| Published dataset | End-to-end consumer invariant |

Do not push every case into a slow end-to-end test. Use [fixture-design.md](references/fixture-design.md) to build fixtures.

Run the pipeline through these sequences and verify target state and checkpoint after each run:

1. initial load
2. same input again
3. new records
4. update to an existing key
5. late-arriving record
6. delete or tombstone
7. failed partial attempt
8. retry
9. backfill overlapping live data

Inject these failures:

- transient source failure
- target write failure
- malformed batch
- validation blocker
- individual bad record
- unavailable checkpoint store

Verify retry limits, atomicity, quarantine evidence, alerting, and safe resume.

Reconcile with an oracle independent of the implementation where possible.

## Deliverable

Return the parts the request needs: the source assessment alone, the test matrix alone, or the full design.

1. Source assessment, when the source is unfamiliar
2. Pipeline contract
3. Load-strategy decision
4. Stage and grain diagram
5. Checkpoint and idempotency design
6. Late-data, delete, and backfill behavior
7. Validation and reconciliation controls
8. Failure, rollback, and replay plan
9. Observability fields
10. Behavior-to-test matrix and multi-run sequence
11. Implementation slices

## Quality Gate

Check the items that apply to the parts returned:

- Grain and keys are explicit at every stage.
- Reruns cannot silently duplicate or corrupt data.
- Checkpoints follow durable validated publication.
- Deletes, late data, and backfills are designed.
- Counts and control totals reconcile.
- Recovery is described before scheduling.
- Observed, declared, and inferred source facts are labeled separately, and sampling limits are explicit.
- Grain and cursor are not conflated, and recommendations map to measured source behavior.
- Unknowns remain visible instead of becoming guessed contracts.
- Incremental tests span multiple runs and use an independent oracle where feasible.
