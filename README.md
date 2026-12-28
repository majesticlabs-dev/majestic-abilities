# Majestic Abilities

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

Majestic Abilities is a portable catalog of agent skills organized into 15 capability categories. It contains 78 catalog skills, seven cookbooks, and two repository-operating skills, and follows the [Agent Skills](https://agentskills.io/) format.

You can install:

- a capability category as a native plugin for Claude Code or Codex;
- the complete catalog as a Pi package;
- individual skills, categories, or cookbooks for supported agents, including Cursor, with the [Vercel Skills CLI](https://github.com/vercel-labs/skills).

## Contents

- [Choose an installation route](#choose-an-installation-route)
- [Install native category plugins](#install-native-category-plugins)
- [Install the Pi package](#install-the-pi-package)
- [Install with the Skills CLI](#install-with-the-skills-cli)
- [Browse the catalog](#browse-the-catalog)
- [Upgrade existing installations](docs/catalog-upgrade.md)
- [Cookbooks](#cookbooks)
- [Engineering workflow guide](#engineering-workflow-guide)
- [Explicit Invocation](#explicit-invocation)
- [Repository model](#repository-model)
- [Development](#development)
- [About Majestic Marketplace](#about-majestic-marketplace)

## Choose an Installation Route

| Need | Route | Installed scope |
| --- | --- | --- |
| One capability category in Claude Code or Codex | Native plugin | All abilities in that category |
| The complete catalog in Pi | Pi package | All category plugins, including their cookbooks |
| One or more selected abilities | Skills CLI | Only the named skills or cookbooks |
| The same selected abilities across several agents | Skills CLI | The named abilities for each selected agent |
| One local category in Cursor during development | Local symlink | All abilities in the linked category |

Native plugins group skills by category. Install just the categories you use to keep the available skill list small.

## Install Native Category Plugins

Each `plugins/<category>/` directory is an Agent Plugins 1.0.0 package. Replace the example category names below with any plugin listed in the [catalog](#browse-the-catalog).

### Claude Code

Add this repository as a marketplace, then install the categories you need:

```sh
/plugin marketplace add majesticlabs-dev/majestic-marketplace
/plugin install majestic-rails@majestic-abilities
/plugin install majestic-engineer@majestic-abilities
```

Use an absolute repository path instead of the GitHub source while developing locally.

Plugin skills are namespaced. For example, invoke `minitest-coder` from `majestic-rails` as:

```text
/majestic-rails:minitest-coder
```

Use `/plugin`, `claude plugin list`, and `claude plugin uninstall <name>` to manage installed plugins. `claude plugin details <name>` reports the projected description token cost.

### Codex

The repository contains a Codex marketplace at `.agents/plugins/marketplace.json`.

From the repository root:

```sh
codex plugin marketplace add .
codex plugin list --marketplace majestic-abilities-codex --available
codex plugin add majestic-rails@majestic-abilities-codex
codex plugin add majestic-engineer@majestic-abilities-codex
```

### Cursor

The supported public Cursor route is the Skills CLI below. There is no documented remote Cursor marketplace import for this repository. For local development from a checkout, symlink the categories you need:

```sh
mkdir -p ~/.cursor/plugins/local
ln -s "$(pwd)/plugins/rails" ~/.cursor/plugins/local/majestic-rails
ln -s "$(pwd)/plugins/engineer" ~/.cursor/plugins/local/majestic-engineer
```

Restart Cursor or run **Developer: Reload Window** after changing the links. The root `.cursor-plugin/marketplace.json` is retained for local manifest validation; it is not presented as a public remote-install route.

## Install the Pi Package

The root `package.json` exposes every category plugin, including its cookbooks, as one Pi package.

```sh
# Install for the current user
pi install git:github.com/majesticlabs-dev/majestic-marketplace

# Install for the current project
pi install git:github.com/majesticlabs-dev/majestic-marketplace -l
```

Use `pi config` to enable or disable package skills.

## Find and Install Relevant Skills

From the project root, temporarily install `majestic-skill-finder`:

```sh
npx skills add \
  https://github.com/majesticlabs-dev/majestic-marketplace/tree/master/tools/majestic-skill-finder \
  --skill majestic-skill-finder \
  --agent codex \
  --yes
```

This installs the temporary finder in `.agents/skills`. The Skills CLI can also create `skills-lock.json` in the project root. Use a low-cost model with a 1M-token context window, such as `deepseek-v4-flash`. Then:

1. Ask your harness (Claude, Codex, Pi, Cursor, etc.) to run `majestic-skill-finder`.
2. Review the recommendations and select the skills to install.
3. Select `.agents/skills` (default) or `.claude/skills` as the project destination.
4. Confirm whether the finder should remove its temporary project files.

## Install with the Skills CLI

The CLI supports Claude Code, Codex, Pi, and Cursor.

List the available abilities:

```sh
# Published repository
npx skills add majesticlabs-dev/majestic-marketplace --list

# Local checkout
npx skills add . --list
```

### Install Skills Manually

Install one skill into a project:

```sh
npx skills add majesticlabs-dev/majestic-marketplace \
  --skill test-reviewer \
  --agent claude-code \
  --yes
```

Select several agents to install the same skill for each one:

```sh
npx skills add majesticlabs-dev/majestic-marketplace \
  --skill test-reviewer \
  --agent claude-code codex pi cursor \
  --yes
```

Install a complete category:

```sh
npx skills add https://github.com/majesticlabs-dev/majestic-marketplace/tree/master/plugins/engineer/skills \
  --skill '*' \
  --agent claude-code codex pi cursor \
  --yes
```

Install the complete catalog:

```sh
npx skills add majesticlabs-dev/majestic-marketplace \
  --skill '*' \
  --agent claude-code codex pi cursor \
  --yes
```

Project installation is the default. Add `--global` or `-g` to any install command for a user-level installation. Omit `--agent` to choose from detected agents interactively.

Common management commands:

```sh
npx skills list --agent claude-code
npx skills list --global
npx skills update --project --yes
npx skills update --global --yes
npx skills remove test-reviewer --agent claude-code --yes
```

The CLI normally recommends symlinks so several agents can share one canonical installation. Add `--copy` when the project requires materialized files.

## Browse the Catalog

The catalog contains 78 skills plus seven cookbooks. Two repository-operating skills bring the Skills CLI inventory to 87 abilities. Follow a category link to browse its skill directories, or run `npx skills add majesticlabs-dev/majestic-marketplace --list` to see the exact inventory.

For Cloudflare, see the [migration guide](docs/catalog-upgrade.md#cloudflare) and [Cloudflare's own skills](https://github.com/cloudflare/skills).

| Category | Plugin | Skills | Focus |
| --- | --- | ---: | --- |
| [Core](plugins/core/skills/) | `majestic-core` | 5 | Root AGENTS.md creation, agent-ready repositories, nested guidance audits, [project wiki maintenance](plugins/core/skills/project-wiki/), context recovery, durable session handoffs, and daily project reviews |
| [Data](plugins/data/skills/) | `majestic-data` | 2 | Pipeline design and testing, source assessment, dbt incremental models, data contracts, and quality gates |
| [DevOps](plugins/devops/skills/) | `majestic-devops` | 8 | OpenTofu (including Cloudflare resources), Ansible, cloud-init, Hetzner, Kamal, secrets, storage, and infrastructure review |
| [Engineer](plugins/engineer/skills/) | `majestic-engineer` | 9 | Verification skill creation and updates, checked statecharts, plan writing and review, test review, [benchmark optimization](plugins/engineer/skills/benchmark-optimization/), scope control, PR descriptions, and code simplification |
| [Founder](plugins/founder/skills/) | `majestic-founder` | 7 | Company values, manual service pilots, plan review, founder fit, finance, technology impact, and launch readiness |
| [Frontend](plugins/frontend/skills/) | `majestic-frontend` | 2 | UI design and cleanup, accessibility and performance reviews, visual verification, and pull request screenshots |
| [Marketing](plugins/marketing/skills/) | `majestic-marketing` | 8 | Positioning, case studies, social content, paid search, YouTube, and standard procedures for calendars, newsletters, and experiments |
| [Misc](plugins/misc/skills/) | `majestic-misc` | 2 | Skill grading and skill structure |
| [Product](plugins/product/skills/) | `majestic-product` | 7 | Discovery, idea vetting, workflow mapping, requirements, user stories, and a standard procedure for roadmaps |
| [Rails](plugins/rails/skills/) | `majestic-rails` | 6 | Hotwire and Stimulus, dialogs, ViewComponent, Minitest, Solid Queue, and Litestream backups |
| [Reasoning](plugins/reasoning/skills/) | `majestic-reasoning` | 3 | Challenge and premortems, reasoning verification, and retrospectives |
| [Sales](plugins/sales/skills/) | `majestic-sales` | 5 | ICP definition, outbound prospecting, pipeline analysis, and standard procedures for sales playbooks and proposals |
| [SEO](plugins/seo/skills/) | `majestic-seo` | 9 | Technical SEO audits, [OG images and social link previews](plugins/seo/skills/og-images/), keyword research, article content, schema, and AI search visibility |
| [Video](plugins/video/skills/) | `majestic-video` | 1 | [Video production](plugins/video/skills/video-production/), motion review, continuity repairs, seamless loops, and web exports |
| [Writing](plugins/writing/skills/) | `majestic-writing` | 4 | Voice design and capture, prose review and revision, headlines, and [scannable formatting that preserves wording](plugins/writing/skills/scannable/) |

Core contains foundational repository and agent-session capabilities. Other categories do not depend on it. Misc is a temporary home for useful portable skills whose long-term category is not settled.

## Repository Skills

Repository-operating skills live under `.agents/skills/`. They maintain this repository and are available when an agent works from this checkout:

- `plugin-release` updates category plugin versions, validates distribution, and publishes an authorized release.
- `sort-hat` decides whether proposed capability guidance belongs in the catalog.

The Skills CLI can discover these skills, but category plugins do not ship them and the Pi package does not load them.

## Cookbooks

Cookbooks are user-invoked workflows that sequence catalog skills by name. They can require only skills available to the model. Catalog skills remain self-contained and do not reference sibling skills.

| Cookbook | Location | Required categories | Purpose |
| --- | --- | --- | --- |
| [`ai-search-visibility-foundation`](plugins/seo/skills/ai-search-visibility-foundation/) | SEO plugin | `majestic-seo` | Establish SEO, entity, crawler, structured-data, and AEO measurement foundations |
| [`seo-operator`](plugins/seo/skills/seo-operator/) | SEO plugin | `majestic-seo` | Select and verify one bounded, evidence-led SEO action |
| [`product-engineering-handoff`](plugins/product/skills/product-engineering-handoff/) | Product plugin | `majestic-engineer`, `majestic-product` | Prepare an approved product direction for engineering |
| [`first-customers`](plugins/sales/skills/first-customers/) | Sales plugin | `majestic-sales` | Plan initial customer acquisition, offers, and evidence tracking |
| [`marketing-plan`](plugins/marketing/skills/marketing-plan/) | Marketing plugin | `majestic-marketing` | Coordinate content channels, growth experiments, and spending decisions |
| [`rails-feature`](plugins/rails/skills/rails-feature/) | Rails plugin | `majestic-engineer`, `majestic-rails` | Build and review a Rails feature end to end |
| [`engineering-workflow`](plugins/engineer/skills/engineering-workflow/) | Engineer plugin | `majestic-engineer` | Coordinate scoped engineering work from investigation through implementation, review, verification, and handoff |

Each cookbook lives in the plugin that owns its primary user trigger and output. Supporting skills can come from other plugins. Cookbook frontmatter declares dependencies in the repository-defined string-valued `metadata.requires` key. Each cookbook's installation command includes the same dependency set because installers do not resolve dependencies.

## Engineering workflow guide

Use the [engineering workflow guide](docs/engineering-workflow.md) to install the workflow, [upgrade a 5.x Skills CLI project](docs/engineering-workflow.md#upgrade-from-engineer-5x), create a project verifier, and request specialized reviews.

## Explicit Invocation

These 15 skills require explicit invocation. Each sets `disable-model-invocation: true` for Claude Code and Pi, and `allow_implicit_invocation: false` in `agents/openai.yaml` for Codex. The frontmatter switch is a [Claude Code](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill) and [Pi](https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/skills.md) extension. [Codex](https://developers.openai.com/codex/skills/) uses its own policy. Strict Agent Skills validators reject the extension. Check target support before distributing these skills to other clients.

A standalone standard operating procedure produces a repeatable deliverable and defers to the team's own process. Invoke it by name. An optional procedure inside a skill ships with its parent and needs no separate install.

- [ai-search-visibility-foundation](plugins/seo/skills/ai-search-visibility-foundation/SKILL.md)
- [editorial-planning](plugins/marketing/skills/editorial-planning/SKILL.md), standard operating procedure
- [engineering-workflow](plugins/engineer/skills/engineering-workflow/SKILL.md)
- [first-customers](plugins/sales/skills/first-customers/SKILL.md)
- [growth-experimentation](plugins/marketing/skills/growth-experimentation/SKILL.md), standard operating procedure
- [marketing-plan](plugins/marketing/skills/marketing-plan/SKILL.md)
- [newsletter-editorial](plugins/marketing/skills/newsletter-editorial/SKILL.md), standard operating procedure
- [plugin-release](.agents/skills/plugin-release/SKILL.md), repository only
- [product-engineering-handoff](plugins/product/skills/product-engineering-handoff/SKILL.md)
- [product-planning](plugins/product/skills/product-planning/SKILL.md), standard operating procedure
- [rails-feature](plugins/rails/skills/rails-feature/SKILL.md)
- [sales-enablement](plugins/sales/skills/sales-enablement/SKILL.md), standard operating procedure
- [sales-proposal](plugins/sales/skills/sales-proposal/SKILL.md), standard operating procedure
- [seo-operator](plugins/seo/skills/seo-operator/SKILL.md)
- [to-tasks](plugins/engineer/skills/to-tasks/SKILL.md)

## Repository Model

Each category has one shared skill tree and three manifest routes:

```text
.claude-plugin/marketplace.json       # Claude Code marketplace
.agents/plugins/marketplace.json      # Codex marketplace
.cursor-plugin/marketplace.json       # Cursor metadata for local validation
package.json                          # Pi package for the complete catalog
plugins/
  <category>/
    plugin.json                       # Portable Agent Plugins manifest
    .claude-plugin/plugin.json        # Claude Code compatibility manifest
    .codex-plugin/plugin.json         # Codex compatibility manifest
    skills/
      <skill-name>/
        SKILL.md
        references/                   # optional
        scripts/                      # optional
        assets/                       # optional
scripts/
  check-agent-plugins.sh
  check-codex-plugins.sh
  check-cookbooks.sh
  check-skills-cli.sh
```

The category root `plugin.json` is authoritative for metadata shared by the portable, Claude Code, and Codex manifests. Category versions are independent. When a category version changes, update its root and native manifests together, plus each marketplace entry that carries the version.

## Development

Create an isolated Python environment and install the source-controlled validation dependencies:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Run the repository checks before committing packaging or cookbook changes. The Codex check uses the Apache-2.0 validator vendored under `scripts/vendor/`; it does not require `~/.codex`.

```sh
scripts/check-agent-plugins.sh
scripts/check-codex-plugins.sh
scripts/check-cookbooks.sh
scripts/check-skills-cli.sh
```

The checks validate plugin manifests, the exact public inventory, matching invocation policies, cookbook placement and dependency eligibility, referenced skill names, cookbook installation commands, default Skills CLI discovery, and installs of `rails-feature`, `first-customers`, `marketing-plan`, and `engineering-workflow` with their declared dependencies, plus `benchmark-optimization`, `company-values`, `manual-service-pilot`, `og-images`, `project-wiki`, `scannable`, and `video-production`. The Skills CLI smoke check requires Node.js and network access for its pinned CLI package. Pass a public repository source as its first argument to test the published source after release.

## License

[MITNC-1.0 (MIT + NO CLAUDE)](LICENSE)

## About Majestic Marketplace

Majestic Marketplace is the GitHub home of Majestic Abilities. The category plugins start at `5.0.0` in this repository and can version independently from there. The [legacy Marketplace branch](https://github.com/majesticlabs-dev/majestic-marketplace/tree/legacy-marketplace) preserves the original Claude Code plugins and installer.


Supported by [Majestic Labs](https://majesticlabs.dev/).

