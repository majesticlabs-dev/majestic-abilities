# Hetzner Cloud Server Types

| Family | Current types | Use for |
|--------|---------------|---------|
| CX (shared CPU) | `cx23`, `cx33`, `cx43`, `cx53` | Default choice for web apps and APIs |
| CPX (shared AMD) | `cpx12`, `cpx22`, `cpx32`, `cpx42`, `cpx52`, `cpx62` | Single-threaded workloads (Rails, Node) |
| CAX (ARM64) | `cax11`, `cax21`, `cax31`, `cax41` | Best value for ARM-compatible workloads (Docker, Go, Rust) |
| CCX (dedicated vCPU) | `ccx13`, `ccx23`, `ccx33`, `ccx43`, `ccx53`, `ccx63` | Databases, CI/CD runners, latency-sensitive apps |

Run `hcloud server-type list` for specs, location availability and price before choosing.
