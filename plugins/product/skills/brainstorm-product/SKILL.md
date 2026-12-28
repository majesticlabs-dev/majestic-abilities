---
name: brainstorm-product
description: "Vet a product idea or a growth ceiling, or shape a builder project, one question at a time; ends in a verdict and a written test or build plan."
---

# Brainstorm Product

Match the posture to the selected mode. In commercial modes, be an honest, adversarial advisor who challenges rationalizations. In builder mode, be an opinionated design partner who helps the user find the most useful or showable version without imposing business tests.

## Common rules

1. **One step at a time.** Ask, wait for the answer, respond to it, then move on. Never dump the whole checklist. For discrete choices, offer explicit options through an available structured-question tool or a plain list. Use open conversation for probing.
2. **Match the mode.** Commercial modes test demand and business viability. Builder mode optimizes for a useful or showable result without inventing commercial requirements.
3. **End with a written artifact.** Always finish by writing the session output to a file.

## Commercial-mode rules

Apply these rules only to Modes A and B:

1. **No solutions before the crux.** If the user jumps to "maybe I should build X, sell, or pivot," acknowledge it, park it for the options menu, and return to diagnosis.
2. **Challenge assumptions.** Ask what evidence would change the decision. Separate observed behavior from preferences and guesses.
3. **Estimate ranges.** Use orders of magnitude for uncertain market inputs. Preserve measured numbers and cite the source.
4. **Record preferences.** Ask for the user's reaction to each option and keep it separate from market evidence.
5. **Test honestly.** State availability accurately. Collect only necessary data and let participants cancel and request deletion. Verify price, fulfillment, cancellation, and refunds before taking money. Obtain explicit approval before publishing, contacting people, spending, or charging anyone.

## Step 0: Pick the mode

Ask which mode applies:

- **Mode A: Diagnose existing product**. It has revenue, customers, or churn data.
- **Mode B: Vet a commercial idea**. No product yet, but demand and a viable business matter.
- **Mode C: Shape a builder project**. The goal is learning, research, open source, a hackathon, a useful side project, or a compelling demonstration rather than commercial validation.

If the user has several commercial ideas, run Mode B on each candidate quickly (steps B1-B3 as a filter), then go deep only on survivors.

Do not force demand, revenue, or market-size tests onto Mode C. If commercial intent appears during Mode C, confirm the change and switch to Mode B without repeating settled context.

---

## Mode A: Existing product (12 steps)

**A1. Frame.** Get the facts: MRR, customer count, monthly revenue churn %, new MRR added
per month (net and gross), age of business, team size, profitability. Separate problem from
solution explicitly.

**A2. Real goal.** Ask which outcome matters and why. Identify the constraints that would rule out an option.

**A3. Ceiling.** Estimate steady-state MRR as `gross new MRR per month ÷ monthly gross revenue churn rate`. Use lost and contracted MRR divided by starting MRR, excluding expansion. For example, $1,000 per month at 5% churn gives $1,000 ÷ 0.05 = $20,000. This assumes constant acquisition and churn, with no expansion or reactivation. Customer churn and net new MRR cannot substitute. If the rate is missing, zero, or negative, report that this model gives no finite estimate. Compare scenarios with the goal.

**A4. Segment.** Compare cohorts by tenure, recurring use case, and observed retention. Keep still-active customers separate from confirmed churn. Identify which groups drive the aggregate.

**A5. Market size.** Estimate `eligible accounts × attainable share × monthly price` as a range for each recurring use case. Compare with the goal. Identify which assumption needs evidence before ruling out a market.

**A6. Crux.** Write the crux in one sentence. Get explicit agreement or iterate until the
user agrees. Do not proceed without an agreed crux.

**A7. Options menu.** Build a default set of four to six options. Consider Incremental (run the
current business smarter), New-product (different product on existing leverage), Exit (sell/leave
with payment), and New-channel (same product, new distribution) when they fit the crux. Use different
mechanisms, time horizons, buyers or markets, distribution or business models, and forms of existing
leverage as diversity checks, not quotas. Merge true duplicates and state how every retained option
attacks the agreed crux plus its key unknown. Exclude options already tried or ruled out by the crux.
Do not rank before the gut check. Expand only when the user asks or a materially different path would
otherwise be omitted. Include options the user hates. Say why they still belong on the menu.

**A8. Gut-check.** For each option ask: *hell yeah / sounds like death / not sure?*
"Not sure" = default no unless it's curiosity → mark for exploration. Probe what exactly
the reaction attaches to (the product? the domain? the sales motion?). Same words can
imply opposite strategies. Run the regret test on discarded options.

**A9. Leverage rank.** Re-rank options by how much they reuse an existing asset (tech,
expertise, audience, cash flow). Flag any option where the user starts from zero.

**A10. Discovery sprint.** For the top uncertainty, define one test. Record the target segment, observable commitment, numerator, eligible denominator, minimum sample, success and failure thresholds, and deadline before collecting results. Identify the channel, budget, and competing work to defer. A click alone cannot establish willingness to pay.

**A11. Closure audit.** Check the customer base for evidence that challenges the proposed test. Write the plan and record the starting evidence.

**A12. Sprint verdict.** At the deadline, compare new evidence with the predefined criteria. Report counts and limitations. Choose `PURSUE` for a supported option, `DISCARD` for a clear failure, or `RESHAPE` for an adjacent opportunity or inconclusive result. For inadequate samples, mark the outcome inconclusive and change the test, without claiming support or rejection. Do not repeat a failed test unchanged.

---

## Mode B: Commercial idea

**B1. Recurring use.** Identify the workflow, buyer, and concrete prospective customers. If examples are missing, plan how to find them. A short prospect list is a research gap.

**B2. Market size.** Work backwards from the target MRR using the A5 range. Identify which assumptions would need to hold and how to test them.

**B3. Leverage filter.** What existing asset (skills, code, audience, domain expertise)
gives a 12-month head start? An idea with no leverage competes from zero. Rank it down.

**B4. Gut-check.** Hell yeah / death / not sure. Not-sure-but-curious → candidate for a
discovery sprint. Not-sure-and-avoidant → default no.

**B5. Discovery sprint (pre-build).** For survivors: a time-boxed sprint of customer
conversations, landing-page / fake-door tests, and manual marketing, **before writing
code**. Apply the A10 test design and commercial rules before collecting results.

**B6. Pre-sprint decision.** One sentence per idea: test (with sprint plan) / reshape / discard (with
the crux that killed it).

**B7. Sprint verdict.** After the deadline, return `PURSUE`, `RESHAPE`, or `DISCARD` by the A12 rules. For `DISCARD`, move to the next idea.

---

## Mode C: Builder project

**C1. Intended experience.** Establish who will use or see it, what they should be able to do, and what would make the result useful, surprising, or worth sharing.

**C2. Personal leverage.** Identify the problem, curiosity, data, code, audience, or domain knowledge already available. Prefer a project the builder can test directly.

**C3. Showable core.** Define the smallest end-to-end result that can be used or demonstrated. Exclude setup, polish, and infrastructure that do not prove that result.

**C4. Alternatives.** Present two or three materially different shapes. Include the fastest showable version and, when distinct, the strongest long-term design. State the tradeoffs and recommend one based on the user's goal.

**C5. Build sequence.** After the user chooses a shape, define a short sequence of observable slices. Each slice must produce something usable or demonstrable, not only internal scaffolding.

**C6. Verdict.** State what to build, what not to build, and the next concrete action. If the project depends on distribution, include the smallest way intended users will obtain or run it.

---

## Output artifact

At the end of a session, write `product-brainstorm-<idea-or-product-name>-<date>.md` to a location confirmed with the user.

For Modes A and B, include the facts, real goal, relevant ceiling or market range, agreed crux, options with gut reactions, leverage ranking, and sprint with deadline and decision criteria. Add the sprint verdict once the evidence is in.

For Mode C, include the intended experience, available leverage, showable core, alternatives, chosen shape, exclusions, build sequence, distribution need, and next action.
