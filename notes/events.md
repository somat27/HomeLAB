# Handling duplicate Proxmox notifications

I wrote an integration that forwards Proxmox notifications to [Pulse](https://github.com/rcourtman/Pulse). Pulse provides the monitoring platform. My integration handles local intake, persistence and delivery.

## One event, two failure windows

![Events pass through a persistent queue before reaching Pulse.](../assets/alerts.png)

**At intake**, the receiver normalizes the event and serializes it with stable key ordering. A unique identity in SQLite prevents identical payloads from creating two queue entries. A new timestamp changes that identity, so repeated reports of the same incident can still produce distinct entries.

**At delivery**, the worker processes pending entries in order and records progress after acknowledgement. If the receiver accepts a request and the worker stops before saving that acknowledgement, the worker may send it again.

| Scenario | Expected behavior from the design |
| --- | --- |
| Same payload arrives with reordered fields | One stored entry |
| Monitoring is temporarily unavailable | Pending work stays in SQLite |
| Acknowledgement is lost | A duplicate delivery is possible |
| The oldest event keeps failing | Later events may wait behind it |

These are observations from reading the integration code. Opening and confirming an alert are separate operations. Each can be retried, so a receiver would need to distinguish the two operations for the same event. I have not verified that the destination supports idempotency keys.

## Reproduce a lost acknowledgement

Run `python3 examples/delivery_check.py` from the repository root.

```text
Plain receiver: 2 attempts, 2 effects
Idempotent receiver: 2 attempts, 1 effect
```

The [simulation](../examples/delivery_check.py) queues the same synthetic ID twice. SQLite keeps a single pending row. The receiver records the effect and raises a timeout. The sender reopens the queue and retries the pending event.

The model has one worker and one operation. It deletes acknowledged rows and keeps receiver state in memory. A real receiver would need to persist the ID and the effect atomically for retries to remain safe after a restart. This experiment makes no requests to Proxmox or Pulse.
