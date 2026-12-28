# Homelab

I run a small virtualization host and a separate NAS. I use them to explore questions that come up when I operate my own services. Can I recover an application from a backup? What happens to an alert if the monitoring service is offline?

**[Start with the recovery experiment](notes/recovery.md)** · [Browse the lab](notes/platform.md) · [Read about event delivery](notes/events.md)

## Experiments and field notes

| Question | What I learned |
| --- | --- |
| [Can a restore pass a row count check and still be wrong?](notes/recovery.md) | A single changed value is enough. Try it locally with Python. |
| [When should a service get its own VM?](notes/platform.md#isolation) | The recovery boundary matters as much as the memory budget. |
| [What happens if an alert arrives twice?](notes/events.md) | A durable queue can filter identical inputs. Delivery has a separate failure window. |
| [Will clients use the second DNS resolver?](notes/continuity.md#dns) | A resolver test and a client failover test answer different questions. |
| [What does a running UPS monitor prove?](notes/continuity.md#power) | Runtime and shutdown behavior need their own tests. |

## Hardware

| Role | Platform | Resources |
| --- | --- | --- |
| Compute | HP Elite Mini 800 G9 | Core i5-12500T · 32 GB RAM · 1 TB NVMe |
| Storage | UGREEN NAS | Intel N100 · 8 GB RAM · 2 × 10 TB HDD |
| Power | Eaton UPS | Network UPS Tools |

## Try it locally

Run from the repository root with Python 3.9 or later. The example uses the standard library, synthetic orders and in-memory SQLite databases. It needs no network access or credentials.

```sh
python3 examples/restore_check.py
python3 -m unittest discover -s examples -v
```

These notes describe selected engineering decisions. The examples deliberately omit deployment details. [Publication boundaries](SECURITY.md)
