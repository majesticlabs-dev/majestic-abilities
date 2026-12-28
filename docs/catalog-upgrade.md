# Upgrade existing installations

Use the sections below to update saved prompts, workflows, and project instructions. An optional procedure ships inside its parent skill. Install the parent and ask it to run the procedure.

## Skills CLI projects

1. Run `npx skills list --agent codex` or substitute the affected agent. Check both the project and `--global` installations. Compare the source in the lockfile, the local files, and any symlink targets. Preserve local edits and anything whose origin is uncertain.
2. Choose the replacement below. Install the current skill and any cookbook dependencies for the intended agents using the project's existing copy or symlink mode. Check for name collisions before switching publishers.
3. Update references to the old name. Test the replacement in a fresh session.
4. Remove only confirmed obsolete Majestic copies with the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-remove), scoped to the intended agent and installation. Skip removal if another agent shares that copy. Verify the other agents and lock entries still work.

## Engineer

Follow the [Engineer 5.x upgrade](engineering-workflow.md#upgrade-from-engineer-5x) for the workflow dependencies, project verifier, and optional reviews.

## DevOps

| Former skill | Current entry point |
| --- | --- |
| `digitalocean-infrastructure` | Ask `opentofu-iac` for the [DigitalOcean cutover procedure](../plugins/devops/skills/opentofu-iac/references/digitalocean.md). |
| `infrastructure-security-review` | Ask `infrastructure-review` for a security review of the specified scope. |

## Cloudflare

The `majestic-cloudflare` plugin was retired in package 0.2.0. Refresh the marketplace and check which installation you have before making changes.

- **Claude Code** disables the retired plugin on marketplace update. To remove a user installation, run [`claude plugin uninstall majestic-cloudflare@majestic-abilities`](https://code.claude.com/docs/en/plugins/cli-reference#plugin-uninstall). For a project or local install, select its original scope.
- **Codex** can retain the plugin configuration after it disappears from the marketplace listing. Use [plugin management](https://developers.openai.com/codex/plugins/) or run `codex plugin remove majestic-cloudflare@majestic-abilities-codex` to clear that installation.
- **Skills CLI** copies can remain on disk. Check their source before installing a same-named skill from Cloudflare.

For Workers, Durable Objects, Wrangler, and related tools, follow [Cloudflare's installation guide](https://github.com/cloudflare/skills#installing). Check its current skill names, including `workers-development` for the former `cloudflare-worker-development`. For `cloudflare-infrastructure`, use the [Cloudflare reference](../plugins/devops/skills/opentofu-iac/references/cloudflare.md) bundled with `opentofu-iac`.

## Rails

The [Rails feature cookbook](../plugins/rails/skills/rails-feature/SKILL.md#installation) now requires only `implementation-planning`, `minitest-coder`, and `test-reviewer`. Reinstall these alongside the cookbook when using individual installs.

| Former skill | Current entry point |
| --- | --- |
| `active-job-coder`, `stimulus-coder` | Use `solid-queue-coder` for Active Job and `hotwire-coder` for Stimulus. |
| `rails-code-review`, `rails-debugger`, `constraints-reviewer`, `performance-reviewer`, `privacy-reviewer` | Ask `rails-feature` for the [Rails review procedure](../plugins/rails/skills/rails-feature/references/rails-review.md). Specify review only for a read-only result. |
| `simplicity-reviewer`, `rails-refactorer` | Use Engineer's `code-simplifier` for behavior-preserving simplification. |
| `dhh-rails-style`, `layered-rails`, `ruby-coder`, `rails-lint` | Follow the application's architecture, style guide, and configured lint commands. |
| Other framework and gem-specific guides | Use the documentation for the version in the application's lockfile. There is no direct replacement for every former skill. |

## Product

| Former skill | Current entry point |
| --- | --- |
| `feature-brief` | Ask `product-requirements` for a one-page brief when the direction is undecided. Use the engineering handoff only after approval. |
| `product-validation` | Use `brainstorm-product` for a discovery sprint and evidence-based verdict. |
| `north-star-metric`, `lifecycle-retention`, `pricing-strategy` | Call `product-planning` by name for the [metric, retention, or pricing procedure](../plugins/product/skills/product-planning/references/decisions.md). |
| `product-decision-alignment`, `stakeholder-conversation-roleplay` | Call `product-planning` for decision alignment or a stakeholder rehearsal. |

## Founder

The two former cookbooks no longer require separate installations. Update saved invocations as follows.

| Former skill or cookbook | Current entry point |
| --- | --- |
| `launch-decision`, `launch-legal-checklist`, `go-to-market-motion` | Use `launch-readiness` for an existing launch plan, audience evidence, route comparison, and escalation questions. |
| `growth-stage-decision` | Use Product's `brainstorm-product` for the evidence sprint and verdict. Review the next commitments with `strategic-plan-review`. |
| `company-strategy`, `operating-priorities` | Ask `strategic-plan-review` to [test the strategy and priorities](../plugins/founder/skills/strategic-plan-review/references/strategy-and-priorities.md) of an existing plan. |
| `fundraising-ask-review` | Ask `bootstrapped-finance` to [review the funding request](../plugins/founder/skills/bootstrapped-finance/references/cash-and-runway.md#review-a-funding-request). |

## SEO

Reinstall [`seo-operator` and its seven dependencies](../plugins/seo/skills/seo-operator/SKILL.md#installation) together. For the draft scripts, remove `--keyword` from `tech_audit.py` and retire `word_count.py` calls. Configure link minimums only when your editorial policy requires them.

| Former skill | Current entry point |
| --- | --- |
| `bofu-keywords`, `topical-authority`, `query-expansion-strategy` | Use `keyword-research` for intent groups, buying queries, and coverage gaps. |
| `entity-triplets` | Ask `ai-search-visibility-foundation` for the entity consistency check. |
| `keyword-strategist`, `structure-architect`, `buyer-journey-mapper` | Ask `seo-audit` to [map the task to canonical pages and internal links](../plugins/seo/skills/seo-audit/references/page-reviews.md). |
| `eeat-analyzer`, `behavioral-seo`, `snippet-hunter`, `geo-content-optimizer` | Review evidence and behavior with `seo-audit`. Use `seo-content` for a rewrite. |
| `analyst-positioning`, `review-management`, `press-release-aeo` | Use the optional page review for independent claims, reviews, and announcement sources. Outreach and publication remain separate. |

## Writing

| Former skill | Current entry point |
| --- | --- |
| `brand-voice`, `style-forensics`, `style-writer` | Choose design, report only, or apply in `voice-dna-kit`. Capture an existing voice from representative samples. |
| `copy-editor` | Ask `prose-reviser` for findings only to leave the source unchanged. |
| `minto-pyramid`, `technical-writing`, `content-writer`, `direct-response-copy` | Ask `prose-reviser` for [format-specific checks](../plugins/writing/skills/prose-reviser/references/editorial-checks.md) on a draft. For new writing, provide a brief directly or apply an existing voice profile. |

## Marketing

Install [`marketing-plan` with `social-content`](../plugins/marketing/skills/marketing-plan/SKILL.md#installation). Call `editorial-planning`, `newsletter-editorial`, or `growth-experimentation` by name for a separate procedure. The cookbook and social skill only prepare plans and drafts.

| Former skill | Current entry point |
| --- | --- |
| `market-research`, `brand-naming`, `offer-design` | Ask `brand-positioning` for the relevant [research, naming, or offer procedure](../plugins/marketing/skills/brand-positioning/references/positioning-decisions.md). |
| `content-repurposing` | Give `social-content` the source asset and requested platform. |
| `community-participation` | Use the community route and [rule check](../plugins/sales/skills/first-customers/references/rule-verification.md) in Sales' `first-customers` cookbook. |

## Reasoning

| Former skill | Current entry point |
| --- | --- |
| `premortem` | Ask `devils-advocate` for a [premortem](../plugins/reasoning/skills/devils-advocate/SKILL.md#premortem-mode) on a chosen plan. |
| `decision-retrospective` | Call `retrospective` for a [decision review](../plugins/reasoning/skills/retrospective/SKILL.md#decision-review) using the record available at the time. |

## Misc

| Former skill | Current entry point |
| --- | --- |
| `lessons-learned` | Ask Reasoning's `retrospective` for [completed work](../plugins/reasoning/skills/retrospective/SKILL.md#completed-work) and provide outcome evidence. |
| `actionable-communication` | Put the desired response style in project instructions or the request. Ask for the result first, ordered actions, prerequisites, and verification. |
| `show-me` | Ask directly for a diagram, call tree, or focused diff. Specify the question and require unknown relationships to be marked. |

## Core

Ask `agent-ready-repository` to audit or split scoped instructions. The former `agents-md-hierarchy` workflow ships as its [nested guidance procedure](../plugins/core/skills/agent-ready-repository/references/nested-guidance.md).

## Data

| Former skill | Current entry point |
| --- | --- |
| `data-source-assessment`, `data-pipeline-testing` | Ask `data-pipeline-design` for a source assessment or multi-run test plan. |
| `dbt-development` | Use the [dbt procedure](../plugins/data/skills/data-pipeline-design/references/incremental-loads.md#dbt) for incremental models and snapshots. Follow project conventions for general dbt development. |
| `csv-wrangling` | Ask `data-pipeline-design` for [CSV recovery](../plugins/data/skills/data-pipeline-design/references/csv-recovery.md) before ingestion. |
| `data-quality`, `anomaly-detection` | Use `data-validation` for quality gates and alerts or ask for an [anomaly review](../plugins/data/skills/data-validation/references/anomaly-review.md). |

## Frontend

Call `frontend-design` for the task below. Request review only to leave files unchanged.

| Former skill | Current procedure |
| --- | --- |
| `visual-validator` | [Verify a rendered change](../plugins/frontend/skills/frontend-design/references/visual-critique.md) against the requested goals, mockup, and states. |
| `ui-code-auditor` | [Review UI code](../plugins/frontend/skills/frontend-design/references/web-interface-standards.md#review-ui-code) in the requested scope. |
| `frontend-performance` | [Measure performance](../plugins/frontend/skills/frontend-design/references/web-interface-standards.md#measure-performance) using traces and real-user data where available. |
