# DigitalOcean provisioning and cutover

Use this procedure when a plan creates or replaces a Droplet, changes its network, or moves production traffic.

1. Confirm the team, project, region, image, size, quota, and backup policy. Check existing resources against the current state and import any already owned by this deployment.
2. Review the [Droplet configuration](https://docs.digitalocean.com/reference/terraform/reference/resources/droplet/) and the provider schema for the locked version. Attach the VPC explicitly, restrict administrative access to approved sources, and check which Droplets match each firewall tag.
3. Check the managed database's trusted sources and private connection path. Verify that the replacement can reach the database before removing the old source.
4. Review the saved plan for replacements, volume detachment, firewall changes, and reserved IP reassignment. [User data](https://docs.digitalocean.com/products/droplets/how-to/provide-user-data/) runs at first boot. Keep credentials out of it and use configuration management for ongoing changes.
5. After approval, bring up the replacement alongside the old host. Verify cloud-init completion, key-based access, service health, and storage mounts. Check a restore before moving persistent data.
6. Move the reserved IP or load balancer target only after the checks pass. Record the previous target, verify the public response and error rate, and keep the rollback target available until the agreed observation window closes.
