# State Management

## State Fundamentals

The state file tracks:
- Resource instance IDs and attributes
- Resource dependencies
- Metadata for provider configuration
- Sensitive values (hence encryption is critical)

## Remote Backends

### S3 Backend (AWS)

```hcl
terraform {
  backend "s3" {
    bucket         = "company-terraform-state"
    key            = "prod/network/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    use_lockfile   = true # OpenTofu 1.10+

    # Optional: assume role for cross-account
    role_arn = "arn:aws:iam::123456789012:role/TerraformStateAccess"
  }
}
```

### GCS Backend (Google Cloud)

```hcl
terraform {
  backend "gcs" {
    bucket = "company-terraform-state"
    prefix = "prod/network"
  }
}
```

### Azure Backend

```hcl
terraform {
  backend "azurerm" {
    resource_group_name  = "tfstate"
    storage_account_name = "companytfstate"
    container_name       = "tfstate"
    key                  = "prod/network.tfstate"
  }
}
```

## OpenTofu State Encryption

OpenTofu's built-in state encryption (not available in Terraform). This applies to every key provider below.

For [existing unencrypted state](https://opentofu.org/docs/language/state/encryption/), back up the state and keys securely and verify the recovery procedure first. Use a PBKDF2 passphrase of at least 16 characters.

1. Add the following method inside `encryption` and temporarily replace the example's `state` block. Keep the selected key provider and encrypted method. Here the encrypted method is named `default`.

   ```hcl
   method "unencrypted" "migrate" {}
   state {
     method = method.aes_gcm.default
     fallback {
       method = method.unencrypted.migrate
     }
   }
   ```

2. Review a fresh plan and apply it with approval to rewrite the state. Verify that the backend contains encrypted state.
3. Remove the unencrypted method and fallback, set `enforced = true` as below, and verify that a new plan can read the state.

### PBKDF2 Key Provider

```hcl
terraform {
  encryption {
    key_provider "pbkdf2" "main" {
      passphrase = var.state_passphrase  # From env: TF_VAR_state_passphrase
    }

    method "aes_gcm" "default" {
      keys = key_provider.pbkdf2.main
    }

    state {
      method   = method.aes_gcm.default
      enforced = true
    }

    plan {
      method   = method.aes_gcm.default
      enforced = true
    }
  }
}
```

### AWS KMS Key Provider

```hcl
terraform {
  encryption {
    key_provider "aws_kms" "main" {
      kms_key_id = "alias/terraform-state-key"
      region     = "us-east-1"
      key_spec   = "AES_256"
    }

    method "aes_gcm" "default" {
      keys = key_provider.aws_kms.main
    }

    state {
      method = method.aes_gcm.default
    }
  }
}
```

### GCP KMS Key Provider

```hcl
terraform {
  encryption {
    key_provider "gcp_kms" "main" {
      kms_encryption_key = "projects/my-project/locations/us/keyRings/my-ring/cryptoKeys/my-key"
      key_length         = 32
    }

    method "aes_gcm" "default" {
      keys = key_provider.gcp_kms.main
    }

    state {
      method = method.aes_gcm.default
    }
  }
}
```

## State Operations

### Viewing State

```bash
# List all resources
tofu state list

# Show specific resource
tofu state show aws_instance.web

# Write state to an already-protected random file and remove it on exit.
umask 077
state_file="$(mktemp)"
trap 'rm -f "$state_file"' EXIT
tofu show -json > "$state_file"
# Inspect only the required fields with jq; never print the full state.
```

### Moving Resources

```bash
# Rename resource
tofu state mv aws_instance.old aws_instance.new

# Move to module
tofu state mv aws_instance.web module.compute.aws_instance.web

# Move from module to root
tofu state mv module.old.aws_vpc.main aws_vpc.main
```

### Removing from State

```bash
# Remove without destroying (for import elsewhere)
tofu state rm aws_instance.imported

# Remove entire module
tofu state rm module.legacy
```

### Importing Existing Resources

```bash
# Import single resource
tofu import aws_instance.web i-1234567890abcdef0

# Import with for_each key
tofu import 'aws_iam_user.users["alice"]' alice

# Import module resource
tofu import module.vpc.aws_vpc.main vpc-12345678
```

### Import Blocks

```hcl
import {
  to = aws_instance.web
  id = "i-1234567890abcdef0"
}

import {
  to = aws_iam_user.users["alice"]
  id = "alice"
}
```

## State Manipulation Best Practices

### Before Refactoring

1. **Backup state securely**: `umask 077; backup_file="$(mktemp)"; tofu state pull > "$backup_file"`
2. **Plan refactoring**: Document all moves needed
3. **Execute moves**: One `tofu state mv` at a time
4. **Verify**: `tofu plan` should show no changes

### Handling Drift

```bash
# Detect drift
tofu plan

# Review a refresh-only plan before changing state
tofu plan -refresh-only -out=refresh.tfplan
tofu show refresh.tfplan
read -r -p "Apply this reviewed refresh plan? [y/N] " reply
case "$reply" in y|Y|yes|YES) ;; *) echo "Refresh cancelled"; exit 1 ;; esac
tofu apply refresh.tfplan
```

### State Recovery

```bash
# Pull state into an already-protected random file
umask 077
state_file="$(mktemp)"
trap 'rm -f "$state_file"' EXIT
tofu state pull > "$state_file"

# Push only after validating the protected recovery file
tofu state push "$state_file"

# Force push is dangerous and requires separate explicit review.
# tofu state push -force "$state_file"
```

## Workspace State Isolation

```bash
# Each workspace has separate state
tofu workspace new staging
# State at: env:/staging/terraform.tfstate

tofu workspace new prod
# State at: env:/prod/terraform.tfstate
```

### Workspace-Aware Backend

```hcl
terraform {
  backend "s3" {
    bucket = "company-terraform-state"
    key    = "network/terraform.tfstate"
    region = "us-east-1"

    # Workspaces stored under workspace_key_prefix
    workspace_key_prefix = "env"
  }
}
```

## State Security

### Sensitive Data in State

State contains sensitive values. Always:

1. **Encrypt at rest**: Use encrypted backend (S3 SSE, GCS encryption)
2. **Use OpenTofu encryption**: Add client-side encryption layer
3. **Restrict access**: IAM policies limiting state bucket access
4. **Audit access**: Enable CloudTrail/audit logs on state bucket
5. **Never commit**: Add `*.tfstate*` to `.gitignore`

### IAM Policy for State Access

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::company-terraform-state/*"
    }
  ]
}
```

## Troubleshooting

### State Lock Issues

```bash
# Force unlock (use with caution!)
tofu force-unlock LOCK_ID

# The lock ID is shown in the error message
```

### Corrupted State

```bash
# Pull into an already-protected temporary file without printing secret-bearing state.
umask 077
state_file="$(mktemp)"
trap 'rm -f "$state_file"' EXIT
tofu state pull > "$state_file"
# Inspect only the required fields with jq or a protected local editor.

# If corrupted, restore from backup or:
# 1. Move old state aside
# 2. Import critical resources
# 3. Let tofu manage going forward
```

### Resource Address Changes

When refactoring causes address changes, use `moved` blocks:

```hcl
moved {
  from = aws_instance.web
  to   = module.compute.aws_instance.web
}

moved {
  from = aws_security_group.main
  to   = aws_security_group.web
}
```
