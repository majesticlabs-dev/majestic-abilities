---
name: infrastructure-review
description: "Review infrastructure as code changes, or audit existing infrastructure, for correctness, exploitable security failures, and deployment safety."
---

# Infrastructure Review

Review evidence, not arbitrary file-count scores. A large infrastructure repository is not automatically overengineered, and a small one is not automatically safe.

Review the changed infrastructure in its provider context. Do not treat the absence of AWS-specific resources, DynamoDB locking, or one provider's private-network attribute as a generic vulnerability.

## Workflow

### 1. Discover the Infrastructure Surface

Identify:

- OpenTofu or Terraform roots and state backends (`*.tf`, `*.tfvars`, `.terraform.lock.hcl`, `terragrunt.hcl`)
- Ansible inventories, playbooks, and roles (`ansible.cfg`, `playbook.yml`, `playbooks/`, `roles/`)
- cloud-init and bootstrap files (`cloud-init*.yml`, `user-data*.yml`, `cloud-config*.yml`)
- providers, regions, environments or workspaces, and secret sources
- deployment tooling and rollout commands (`Makefile`, `Taskfile.yml`, `wrangler.jsonc`, `wrangler.toml`, `docker-compose*.yml`)
- existing modules or shared stacks
- the exact diff and resources affected, or the full scope for an audit of existing infrastructure

### 2. Run Repository-Native Checks

Prefer commands already documented in the repository. Typical OpenTofu checks are:

```sh
tofu fmt -check -recursive
tofu validate
tofu plan -out=tfplan
tofu show tfplan
```

Run configured security scanners such as `trivy config`, `checkov`, or policy tests when present. Do not introduce a scanner merely to claim coverage.

For Ansible, run the configured syntax, lint, and inventory checks. Do not invent commands that the project cannot reproduce.

### 3. Review Correctness and Provider Fit

Confirm:

- resource relationships and ordering match the intended topology
- imports, moves, and replacements preserve state ownership
- provider-specific behavior is verified against current documentation
- network, DNS, certificate, storage, and database changes have explicit rollout effects
- region, quota, availability, and cost assumptions are visible

Load [provider-checks.md](references/provider-checks.md) for focused platform questions.

### 4. Review Maintainability and Simplicity

Load [quality.md](references/quality.md). Challenge:

- abstraction without demonstrated reuse
- duplicated environment trees that drift
- hidden values and unclear naming
- broad modules or roles with unrelated responsibilities
- imperative scripts replacing declarative resources without a reason

Do not demand flattening when isolation, reuse, ownership, or provider constraints justify structure.

### 5. Review Security

Review the diff first, then inspect the surrounding resources needed to understand behavior. Identify public entry points, administrative paths, secret sources, CI identities, production data stores, and backup paths.

#### State

- remote state is access-controlled and encrypted where supported
- locking or equivalent concurrency protection is enabled when the backend supports it
- state, plans, and crash logs are excluded from version control and artifact exposure
- state migrations and imports preserve ownership

#### Secrets and Identity

- no credentials or secret defaults appear in source, plans, logs, or user data
- CI and provider identities use least privilege
- long-lived personal credentials are not used for automation
- secret rotation and revocation paths are explicit

#### Network

- administrative ports are not open to the world
- databases and internal services use private paths where supported
- firewall and security-group rules are narrow, directional, and attributable
- public exposure is intentional and documented

#### Compute and Bootstrap

- root login and password authentication are disabled unless justified
- downloaded scripts and packages have trusted, pinned sources
- bootstrap output does not leak secrets
- patching, monitoring, and recovery ownership are defined

#### Data and Storage

- public access is blocked unless explicitly required
- encryption, retention, backup, and restore behavior match the data classification
- destructive lifecycle settings are reviewed
- production databases have appropriate availability and recovery controls

#### Validate Findings

For every finding:

1. cite the exact file and line
2. explain the attack or failure path
3. confirm the provider semantics from current documentation
4. distinguish exploitable risk from optional hardening
5. propose the smallest safe remediation

Do not report regex matches as confirmed vulnerabilities without reading the resource context.

#### Severity

- **Critical:** direct credential exposure, public sensitive data, or immediately exploitable administrative access
- **High:** practical compromise or major data-loss path requiring limited preconditions
- **Medium:** meaningful defense-in-depth, availability, or recovery gap
- **Low:** hardening improvement with limited present impact

Security findings are not averaged away by a good maintainability score.

### 6. Review Deployment Safety

Use [verification-checklist.md](references/verification-checklist.md). Confirm:

- the plan was generated from the intended workspace and variable set
- destructive and replacement actions are understood
- backups, rollback, and recovery paths exist where needed
- staged rollout or maintenance-window requirements are explicit
- documentation and runbooks change with operational behavior

## Report Format

```markdown
# Infrastructure Review

## Verdict
APPROVED | NEEDS CHANGES

## Blocking Findings
- [severity] `path:line` - problem, impact, smallest correction

## Non-Blocking Risks
- risk and owner

## Validation
- commands run
- providers and environments reviewed
- plan summary
- unresolved assumptions
```

Use `NEEDS CHANGES` when any confirmed Critical or High finding remains unresolved, and for correctness, destructive-change, or unrecoverable rollout blockers. Do not pad the report with praise.
