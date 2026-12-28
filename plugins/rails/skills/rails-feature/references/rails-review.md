# Rails change review

Use for a requested review or a targeted investigation. Keep review-only work read-only. For a defect, reproduce the failing request or job with disposable data, identify the first relevant application frame, and trace the path from input to persisted or rendered result.

1. Check the diff against the intended behavior. Read the locked Rails and Ruby versions, application defaults, database adapter, queue backend, and deployment order where they affect the change.
2. Follow one affected record through the route, scoped lookup, policy, write, and response. Check HTML and Turbo failures, tenant boundaries, and what a different user can see in cached fragments and broadcasts.
3. For a new invariant, compare model validations with database indexes, foreign keys, null handling, and delete behavior. Exercise conflicting writes when correctness depends on uniqueness. Check whether existing rows can satisfy a new constraint before it is enforced.
4. Trace callbacks, jobs, and mail through commit and rollback. Check what a retry duplicates and what happens if the record disappears or the tenant context changes.
5. For a performance concern, compare query counts or timings at two realistic input sizes. For a privacy concern, follow the affected fields into logs, job arguments, exports, and retention paths. Use synthetic values for evidence.
6. Run the smallest relevant request, job, or system test. Report each confirmed defect with its location, triggering conditions, observed impact, and smallest correction. Separate unverified risks from reproduced failures.
