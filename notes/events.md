# Handling duplicate Proxmox notifications

I wrote an integration that forwards Proxmox notifications to [Pulse](https://github.com/rcourtman/Pulse). Pulse provides the monitoring platform. My integration handles local intake, persistence and delivery.

## One event, two failure windows

**At intake**, the receiver normalizes the event and serializes it with stable key ordering. A unique identity in SQLite prevents identical payloads from creating two queue entries. A new timestamp changes that identity, so repeated reports of the same incident can still produce distinct entries.

**At delivery**, the worker processes pending entries in order and records progress after acknowledgement. If the receiver accepts a request and the worker stops before saving that acknowledgement, the worker may send it again.

| Scenario | Expected behavior from the design |
| --- | --- |
| Same payload arrives with reordered fields | One stored entry |
| Monitoring is temporarily unavailable | Pending work stays in SQLite |
| Acknowledgement is lost | A duplicate delivery is possible |
| The oldest event keeps failing | Later events may wait behind it |

These are code-level expectations. A useful next experiment would stop a worker immediately after a simulated acknowledgement and count the resulting deliveries after restart. A destination that accepts an idempotency key could use the same event identity to recognize a retry.

I keep operational payloads private. Even a short notification title can identify a machine or workload.
