# Ansible Integration for Hetzner

## Post-Provisioning with Ansible

The cloud-init example creates `deploy` and disables root login. Wait for first boot to finish and verify key access as `deploy` before running Ansible. For a different image, select its configured SSH user.

```hcl
# outputs.tf
output "server_ip" {
  value       = hcloud_server.app.ipv4_address
  description = "Server IP for Ansible inventory"
}

output "ansible_inventory" {
  value = <<-EOT
    [web]
    ${hcloud_server.app.ipv4_address} ansible_user=deploy
  EOT
  description = "Ansible inventory content"
}
```

## When to Use Each Approach

| Approach | Use Case |
|----------|----------|
| Cloud-init only | Immutable infra, destroy/recreate pattern |
| Ansible only | Existing servers, complex multi-step config |
| Cloud-init + Ansible | First boot basics, then Ansible for hardening |
