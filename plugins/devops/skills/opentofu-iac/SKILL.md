---
name: opentofu-iac
description: "Build and maintain OpenTofu infrastructure, including DigitalOcean and Cloudflare resources, provider configuration, plans, modules, and state."
---

# OpenTofu Infrastructure as Code

## ⚠️ SIMPLICITY FIRST - Default to Flat Files

**ALWAYS start with the simplest approach. Only add complexity when explicitly requested.**

### Simple (DEFAULT) vs Overengineered

| Aspect | ✅ Simple (Default) | ❌ Overengineered |
|--------|---------------------|-------------------|
| Structure | Flat .tf files in one directory | Nested modules/ + environments/ directories |
| Modules | None or only remote registry modules | Custom local modules for simple resources |
| Environments | Workspaces OR single tfvars | Duplicate directory per environment |
| Variables | Inline defaults, minimal tfvars | Complex variable hierarchies |
| File count | 3-5 .tf files total | 15+ files across nested directories |

### When to Use Simple Approach (90% of cases)

- Managing 1-5 resources of each type
- Single provider, single region
- Small team or solo developer
- Standard infrastructure patterns

### When Complexity is Justified (10% of cases)

- Enterprise multi-region, multi-account
- Reusable modules shared across teams
- Complex dependency chains
- User explicitly requests modular structure

**Rule: If you can define everything in 5 flat .tf files, DO IT.**

### Simple Project Structure (DEFAULT)

```
infra/
├── main.tf           # All resources
├── variables.tf      # Input variables
├── outputs.tf        # Outputs
├── versions.tf       # Provider versions
└── terraform.tfvars  # Variable values (gitignored)
```

## Overview

OpenTofu is a community-driven, open-source fork of Terraform under MPL-2.0 license, maintained by the Linux Foundation. It uses HashiCorp Configuration Language (HCL) for declarative infrastructure management across cloud providers.

## OpenTofu-specific

- **State and plan encryption:** built into OpenTofu. Existing unencrypted state needs an `unencrypted` method as `fallback` for the first apply; see [state-management.md](references/state-management.md).
- **S3 locking:** use `use_lockfile = true` (OpenTofu 1.10+) instead of a DynamoDB table. For a [staged migration](https://opentofu.org/docs/language/settings/backends/s3/), enable both locks and run `tofu init -reconfigure` on every workstation and CI runner. Confirm all writers use the S3 lock before removing `dynamodb_table`. Reinitialize each client after the change.
- **Lockfile:** commit `.terraform.lock.hcl` so provider versions and checksums are reviewed.

## Detailed Reference

- [restored-examples.md](references/restored-examples.md) - Modules, state, CLI workflow, and common patterns
- [project-scaffolding.md](references/project-scaffolding.md) - Directory structure, .gitignore, next_steps output, security-first variables
- [post-provisioning.md](references/post-provisioning.md) - bin/setup-server scripts for post-infra, pre-deployment setup
- [state-management.md](references/state-management.md) - State operations and encryption
- [makefile-automation.md](references/makefile-automation.md) - Makefile workflows for plan/apply/destroy
- [cloudflare.md](references/cloudflare.md) - Cloudflare provider migration and plan review
- [digitalocean.md](references/digitalocean.md) - DigitalOcean provisioning and cutover procedure
