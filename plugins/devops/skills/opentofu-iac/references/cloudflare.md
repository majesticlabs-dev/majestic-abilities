# Cloudflare with OpenTofu

## Provider

```hcl
terraform {
  required_providers {
    cloudflare = {
      source  = "cloudflare/cloudflare"
      version = "~> 5.0"
    }
  }
}
```

Never reuse v4 resource names: `cloudflare_record` is now `cloudflare_dns_record`, and `cloudflare_access_*` is now `cloudflare_zero_trust_access_*`. Follow the [official v4-to-v5 migration guide](https://registry.terraform.io/providers/cloudflare/cloudflare/latest/docs/guides/version-5-upgrade) before editing state.

Confirm attributes with `tofu providers schema -json` instead of writing them from memory.

## Existing Resources

Import existing zones, records, rulesets, certificates, and load balancers; do not recreate them.

## TLS

Use Full (strict) with a valid or Cloudflare Origin CA certificate. Never use Flexible for production or authenticated origins.

## Block Apply

Do not apply a plan with any of these unexpected changes:

- record deletion
- nameserver change
- TLS weakening
- broader access
- a ruleset replacement that loses ordering

## Token Permissions

Token permissions are listed at https://developers.cloudflare.com/fundamentals/api/reference/permissions/. Zone settings need Zone Settings Edit, WAF rulesets need Zone WAF Edit, and cache rules need Cache Rules Edit; Zone Edit covers none of them.
