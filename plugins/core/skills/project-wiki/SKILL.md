---
name: project-wiki
description: "Derive design principles from project decisions, or create, update, query, and audit a project wiki of decisions, how-to guides, and recurring pitfalls grounded in repository sources."
---

# Project Wiki

Use the wiki for knowledge that remains useful across tasks. Keep temporary progress, personal notes, secrets, and sensitive data out of shared pages. A request to answer a question or audit the wiki is read-only unless the user also asks for edits.

## Locate the wiki

Follow the project's documentation layout and contribution rules. Look for an existing index, topic pages, decision records, and change history. Search for the relevant concept and its former names before creating a page. Link to an authoritative runbook or decision record instead of maintaining a second copy.

If setup is requested and no location exists, start with `docs/wiki/index.md`. Give each topic a relative link and a one-line description of the question it answers. Add pages only for supported facts. Leave unrelated documentation, agent instructions, and automation alone. When the root instructions lack a wiki link, suggest a single line in the setup report using the actual path, such as `Check docs/wiki/index.md for decisions and pitfalls relevant to the area you are changing.`

## Record a decision, procedure, or pitfall

1. **Identify the durable change.** Compare the new evidence with the existing page. If the answer has not changed and no correction is needed, leave the wiki and its history untouched.
2. **Verify the claim.** Check current behavior against the relevant implementation, tests, or a safe command. Cite a decision record or other explicit evidence for the rationale. Label unknown reasons and distinguish proposals from adopted decisions.
3. **Update the closest topic.** Use a stable title and link the evidence next to the claim. For a decision, include its date, rationale, consequences, and what it supersedes. For a procedure, include prerequisites, steps, and the observable result. For a pitfall, pair the symptom with the verified cause, remedy, and check.
4. **Keep navigation current.** Update the index and affected cross-links. Follow the existing history convention. In a new wiki, append a dated summary with a topic link to `log.md` for each substantive update. Preserve prior decisions as history when practice changes.
5. **Verify the written result.** Follow links from the index through the changed page to its sources. Check examples against the current project and run its documentation checks when available. Report the changed paths and any unverified claims.

## Derive design principles

Use this when asked which tradeoffs should guide future decisions. Return the principles in the answer unless the user requests a wiki update.

1. **Trace a real choice.** Link the decision and its rationale. Identify the alternative the team gave up and why. Repeated code patterns alone establish a convention. Label an inferred rule `Proposed` and use `Adopted` only when a project source explicitly supports the rule.
2. **Write a rule that changes a choice.** State when it applies, what to favor, what cost to accept, and why. Name an exception or a case outside its scope. Drop slogans that favor every option.
3. **Check the boundary.** Apply the rule to a different decision and look for a counterexample. Label hypothetical cases. Narrow the rule or surface a conflict when the evidence disagrees. Record what would cause the team to revise or retire it.

For example, a team that chose explicit row errors over a faster invoice import might propose “Account for every submitted row, even when validation takes longer.” A preview may sample rows if it clearly reports that scope. The final import must account for the whole file.

## Answer a question

Start at the index and follow relevant links. Check time-sensitive claims against current sources. Answer with the topic link and the supporting file, test, or decision record. If the page disagrees with the code, explain what each establishes and flag the discrepancy. When evidence is missing, say what remains unknown. Do not create a wiki or log the query.

## Audit or repair

Compare the index with the topic files. Check for broken links, unreachable pages, duplicated or contradictory guidance, superseded decisions presented as current, and commands or paths that have changed. A page's age alone does not establish staleness.

For each issue, give the page, conflicting evidence, and smallest correction. Distinguish missing evidence from a confirmed error. When repairs are requested, update the affected topics and repeat the failed checks. Report the scope inspected and anything left unresolved.
