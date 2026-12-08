# Daily review plan template

Use this structure for the saved plan. Omit empty sections except **Priorities**; if none are warranted, say so. Include decisions, completed work, or failed approaches only if they change what to do next.

```markdown
# Daily review — <review date YYYY-MM-DD>

- Next workday: <YYYY-MM-DD> (<user's time zone>)
- Project: <name> · Branch: <branch> · Revision: <short SHA>

## Urgent risks

- <What could happen> — <evidence>; immediate action: <what the user could do>.

## Priorities

1. **<Verb + object>**
   - Why now: <reason> (<file and line, commit, issue, PR, CI run, or session decision>).
   - First move: <specific action that takes about 15 minutes or less>.
   - Done when: <observable result the next review can verify>.

## Deferred

- <Item> — <why it can wait>.

## Unchecked evidence

- <Source> — <why it was not checked and what remains unknown>.
```

## Example

# Daily review — 2026-04-16

- Next workday: 2026-04-17 (America/Chicago)
- Project: inventory-api · Branch: `fix/import-retry` · Revision: `a21e4d0`

## Priorities

1. **Fix the duplicate-row retry in the importer**
   - Why now: The maintainer asked for the fix before the release review (PR #42, change requested on `src/importer.py:84`).
   - First move: Open the review thread and run `pytest tests/test_importer.py -k retry`.
   - Done when: The retry test proves that importing the same row twice stores it once, and PR #42 contains the passing fix.

## Deferred

- Rewrite the import guide — it can wait until the retry behavior is settled.

## Unchecked evidence

- Default-branch CI — the hosting service did not return recent runs, so CI health is unknown.
