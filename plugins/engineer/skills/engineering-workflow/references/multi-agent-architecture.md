# Multi-agent architecture

1. Compare the proposed product with one agent plus deterministic software. Require a specific benefit from separate context, permissions, lifecycle, or evaluation for each additional role. Stop at the simpler design if it meets the goal.
2. Assign one owner to each decision and mutable artifact. Define each role's inputs, accepted outputs, allowed tools, and actions requiring approval.
3. Specify each handoff with its producer, consumer, schema, acceptance check, and durable state. Identify how the consumer recognizes a duplicate and resumes after a timeout.
4. Trace a failure immediately after an external effect but before acknowledgment. Show how a retry reconciles the outcome without repeating the effect, or where a human must intervene.
5. Compare the design with the single-agent baseline on the same tasks. Report completion quality, handoff failures, latency, cost, and the limits that stop retries. Mark unmeasured benefits as hypotheses.
