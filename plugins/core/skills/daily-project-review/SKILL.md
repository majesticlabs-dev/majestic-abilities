---
name: daily-project-review
description: "Wrap up a coding project's workday with up to three evidence-backed priorities, or recheck its saved plan before starting the next workday."
---

# Daily Project Review

Use this when the user asks to close out a project's workday, plan the next workday, or revisit a saved daily plan. A greeting alone is insufficient. A request to transfer or resume one active task belongs to the session handoff workflow.

Keep the review scoped to the requested project. Inspect local and remote state through available read-only tools. The only writes are the wrap-up plan and, if using the default local plan directory, its ignore file. Surface urgent risks promptly and leave their resolution to a separately authorized action.

## Wrap up

1. **Inspect current state.** Use the evidence checklist below. Start from the last review when available; otherwise focus on the current workday. Read the previous plan, current session decisions, and project notes for open commitments, deadlines, and unfinished work.
2. **Choose up to three priorities.** Start with unresolved risks, then work that unblocks someone, deadlines before the next review, unfinished work with useful context still fresh, and important work that can now advance. Break ties by the smallest useful first action. Park lower-priority work and leave the list empty if the evidence supports no priority.
3. **Make each priority actionable.** Write an action, why it matters now, a source reference, a first move small enough to start in about 15 minutes, and an observable completion condition. Keep completed work, decisions, and failed approaches only when they affect the next workday.
4. **Save and verify.** Use the user's chosen or established project location for daily plans. Otherwise save `.daily-reviews/YYYY-MM-DD.md` at the project root, with a local `.gitignore` containing `*` if the directory is not already ignored. Use a numbered suffix for another plan on the same date. If the destination is unavailable, return the plan in chat. Re-read the saved plan and confirm a fresh session could begin the first action from it alone. Reply with urgent risks, the ranked list, and the saved path.

### Evidence checklist

- **Local Git:** Check branch and revision; staged, unstaged, and untracked changes; and in-progress operations such as a merge, rebase, or cherry-pick. Check whether the branch has an upstream and whether it is ahead or behind the cached upstream. No upstream is not proof the branch is unpublished.
- **Reviews, issues, and CI:** When accessible, check the user's open PRs or merge requests, incoming review requests, assigned or directly relevant issues, and recent CI on the current and default branches. Use the project's available tools; do not require a particular hosting service or CLI.
- **Evidence gaps:** Name each source that could not be checked. Distinguish a verified empty result from an unchecked source, and cached Git state from verified remote state.

### Plan format

Use [the plan template and example](references/plan-template.md) when saving a review. Use absolute dates in the user's time zone.

## Start the next workday

1. Read the requested plan or the latest saved plan for this project. Use [the plan template](references/plan-template.md) to locate the recorded revision, evidence, and completion conditions. If there is no saved plan, say so and offer a fresh review.
2. Compare the recorded branch and revision with current state. Use the evidence checklist to look for new risks, blockers, or deadlines that outrank the plan. Check each priority against the evidence that could confirm its completion or change its urgency, including a direct lookup of any relevant PR or issue whose absence from an open list proves nothing. Flag any missing evidence that could affect the ranking.
3. Mark each prior priority as still valid, completed, changed, or unverified, with the evidence or gap. Drop confirmed completions from the queue and rank the remaining and newly discovered work using the wrap-up order. Report up to three priorities and the first move for the top one. Leave the saved plan as the record of the wrap-up.
