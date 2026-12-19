# Threat Model for a Change

Read the project's security policy, relevant design decisions, and existing threat model where available. Keep the review within the requested change. A missing document alone is no evidence of a defect.

## Trace the affected boundary

1. Identify the asset, the operation, and who may perform it. Cite the policy or requirement that establishes the expected access. Label inferred rules as assumptions.
2. Follow the changed flow from the originating user or service to the component that reads, writes, or shares the asset. Identify where identity, ownership, tenant, or privilege changes and which component enforces the decision.
3. Compare the expected decision with the implementation and relevant tests. Record what confirms the allowed case and the denied case, including whether protected state stays unchanged after denial. Use existing checks or authorized disposable fixtures.
4. State which paths, roles, or environments remain unexamined and how that limits the conclusion. A passing check for one caller establishes only that caller's behavior.

For example, a policy may allow only members of a workspace to download its reports. A test that a member can download a report covers availability for that member. If the review cannot establish what happens for a nonmember, record the missing evidence under residual risk. Reserve findings for demonstrated violations with a concrete consequence.

Keep sensitive values out of the review. Follow the project's disclosure policy and the user's authorization for any separate report or external action.
