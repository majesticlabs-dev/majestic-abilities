# Incremental Loads and Backfills

## Strategy Selection

Use full refresh when the dataset is small enough to replace safely or no trustworthy change signal exists.

Use incrementality only when the source exposes one of:

- immutable ordered event identifier
- durable log offset
- monotonically advancing cursor
- reliable update timestamp plus deterministic tie-breaker
- source-supported change data capture

## Composite Watermarks

A timestamp alone can repeat. Pair it with a stable tie-breaker and order by both:

```text
(updated_at, source_id) > (last_updated_at, last_source_id)
ORDER BY updated_at, source_id
```

This does not solve late updates whose timestamp falls behind the committed watermark. Use an overlap window and idempotent target writes when that is possible.

## Checkpoint Commit

For each cursor range:

1. Read the checkpoint.
2. Extract a bounded range.
3. Normalize and validate.
4. Write idempotently.
5. Reconcile counts and control totals.
6. Publish output.
7. Commit the new checkpoint.

Never commit step 7 before durable completion of the required earlier steps.

## Late and Corrected Data

Define:

- expected lateness distribution
- overlap duration
- mutable history window
- correction precedence
- deduplication version or tie-breaker
- behavior beyond the correction window

Monitor how many accepted changes arrive through the overlap. That evidence should tune the window.

## Deletes

Choose explicitly:

- source tombstone applied to target
- soft delete with source deletion timestamp
- periodic anti-join reconciliation
- snapshot replacement
- append-only retention with current-state view

A pipeline that copies inserts and updates but ignores source deletes is not a complete mirror.

## CDC

For change data capture, record:

- source log position
- transaction ordering
- event identifier
- operation type
- before and after values when available
- schema version

Handle duplicate delivery and transaction boundaries. Preserve enough provenance to replay events without repeating irreversible side effects.

## Backfills

Design backfills as bounded ranges with the same transform and validation contract as live data.

Specify:

- range partitioning
- concurrency limit
- interaction with live loads
- target write isolation
- checkpoint behavior
- reconciliation per range
- retry and resume
- cleanup of partial output

Do not let a historical backfill advance the live checkpoint accidentally.

## Full Refresh Publication

For replaceable datasets:

1. Build into hidden staging or a new immutable version.
2. Validate and reconcile.
3. Publish atomically through a transaction, swap, or version pointer.
4. Retain the previous version long enough for rollback.

Do not expose a table or directory while it is only partially replaced.

## dbt

Confirm the project version, adapter, grain and materialization. Use `source()` for declared sources and `ref()` for dbt dependencies. Review compiled SQL and the SQL the adapter executes. Check contracts with [data tests](https://docs.getdbt.com/docs/build/data-tests) on the built relation.

### Incremental models

1. Separate the arrival cursor from the version that determines which change wins. If records can arrive behind the cursor, define overlap and reconciliation beyond it.
2. Choose an [adapter-supported strategy](https://docs.getdbt.com/docs/build/incremental-models). For keyed replacement, test that keys are non-null and unique in both the incoming result and the target. [`unique_key`](https://docs.getdbt.com/reference/resource-configs/unique_key) configures matching. It does not enforce uniqueness.
3. Resolve competing versions before writing. Filtering out a tombstone before ranking can resurrect a deleted key. Keep the winning tombstone in state and filter it from the consumer view.
4. Exercise the initial build and incremental branches, exact replay, late updates, stale retries and deletes. Compare to independent fixtures and a full rebuild in an isolated schema.

### Example with an ordered arrival log

This [PostgreSQL](https://docs.getdbt.com/reference/resource-configs/postgres-configs) model assumes retained history, a non-null `order_id` and a non-null `revision` that increases uniquely per order at the source. Validate those assumptions upstream. Each change carries a non-null `is_deleted` flag. `arrived_batch` identifies the closed batch in which it became visible, even for late events.

Supply integer [dbt variables](https://docs.getdbt.com/reference/dbt-jinja-functions/var) for both batch bounds. Set `after_batch` to the last published checkpoint and `through_batch` to a fully visible upper bound at or beyond that checkpoint. Serialize writers. Use an isolated target for historical cutoffs.

```sql
{{ config(materialized='incremental', unique_key='order_id',
          incremental_strategy='delete+insert') }}
{% set lower = var('after_batch') %}
{% set upper = var('through_batch') %}
{% if execute and (lower is not integer or upper is not integer or upper < lower) %}
    {{ exceptions.raise_compiler_error('Expected ordered integer batch bounds') }}
{% endif %}

with history as (
    select order_id, revision, arrived_batch, is_deleted, amount
    from {{ source('raw', 'order_changes') }}
    where arrived_batch <= {{ upper }}
),
changed as (
    select distinct order_id from history
    {% if is_incremental() %}
    where arrived_batch > {{ lower }}
    {% endif %}
),
ranked as (
    select h.*,
           row_number() over (
               partition by h.order_id order by h.revision desc
           ) as position
    from history h
    join changed c on h.order_id = c.order_id
)
select order_id, revision, is_deleted, amount
from ranked
where position = 1
```

Rank all retained versions of each changed key through the cutoff. A stale arrival cannot replace a newer revision. An absent key in a partial batch is not a delete. Publish only validated results, then advance the external checkpoint. A dbt build alone does not make failing data tests roll back a published relation.

### Snapshots

Use [snapshots](https://docs.getdbt.com/docs/build/snapshots) for observed history of mutable rows. Choose a stable unique key. Prefer the timestamp strategy if the update timestamp reliably advances on every change. Otherwise use the check strategy with explicit columns. Changes between observations can be missed.

For a complete source image, [`hard_deletes`](https://docs.getdbt.com/reference/resource-configs/hard-deletes) on supported adapters from dbt 1.9 defaults to `ignore`. Use `invalidate` to close an interval or `new_record` for an explicit deletion row. Never infer deletions from a partial extract. Plan migration of existing snapshot tables before enabling the setting. Verify deletion and reappearance in a disposable target.
