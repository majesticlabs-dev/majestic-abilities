---
name: daily-project-review
description: "Wrap up a coding project's workday with up to three evidence-backed priorities, or recheck its saved plan before starting the next workday."
---

# Daily Project Review

Use this when the user asks to close out a project's workday, plan the next workday, or revisit a saved daily plan. A greeting alone is insufficient. A request to transfer or resume one active task belongs to the session handoff workflow.

Keep the review scoped to the requested project. Inspect local and remote state through available read-only tools. The only writes are the wrap-up plan and, if using the default local plan directory, its ignore file. Surface urgent risks promptly and leave their resolution to a separately authorized action.

## Wrap up

1. **Inspect current state.** Check the branch and revision, unfinished operations, uncommitted or local-only work, and relevant recent changes. Read the previous plan, current session decisions, and project notes for open commitments, deadlines, and unfinished work. Check relevant reviews, issues, and CI when those sources are available. Label unchecked sources and distinguish cached Git state from verified remote state.
2. **Choose up to three priorities.** Start with unresolved risks, then work that unblocks someone, deadlines before the next review, unfinished work with useful context still fresh, and important work that can now advance. Break ties by the smallest useful first action. Park lower-priority work and leave the list empty if the evidence supports no priority.
3. **Make each priority actionable.** Write an action, why it matters now, a source reference, a first move small enough to start in about 15 minutes, and an observable completion condition. Keep completed work, decisions, and failed approaches only when they affect the next workday.
4. **Save and verify.** Use the user's chosen or established project location for daily plans. Otherwise save `.daily-reviews/YYYY-MM-DD.md` at the project root, with a local `.gitignore` containing `*` if the directory is not already ignored. Use a numbered suffix for another plan on the same date. If the destination is unavailable, return the plan in chat. Re-read the saved plan and confirm a fresh session could begin the first action from it alone. Reply with urgent risks, the ranked list, and the saved path.

### Plan contents

- Review date and intended workday as absolute dates in the user's time zone, with project, branch, and revision when available.
- Urgent risks, with what could happen and the immediate action the user could take.
- Up to three ranked priorities, each with its evidence, first move, and completion condition.
- Relevant deferred work and unchecked evidence sources.

## Start the next workday

1. Read the requested plan or the latest saved plan for this project. If there is no saved plan, say so and offer a fresh review.
2. Compare the recorded branch and revision with current state. Check each priority against the evidence that could confirm its completion or change its urgency, including a direct lookup of any relevant PR or issue whose absence from an open list proves nothing. Check for new risks, blockers, or deadlines that outrank the plan. Flag any missing evidence that could affect the ranking.
3. Mark each prior priority as still valid, completed, changed, or unverified, with the evidence or gap. Drop confirmed completions from the queue and rank the remaining and newly discovered work using the wrap-up order. Report up to three priorities and the first move for the top one. Leave the saved plan as the record of the wrap-up.
