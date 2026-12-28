# A backup is only the start of a recovery test

During a migration I restored a PostgreSQL export in isolation and compared row counts table by table. I also restored a full VM backup into a disposable guest. Those checks covered one migration. They give me no guarantee about the next archive.

A question remained. How much could change while every table still had the expected number of rows?

## Reproduce the gap

Run `python3 examples/restore_check.py` from the repository root. The [example](../examples/restore_check.py) copies a tiny SQLite database into memory and changes one order total by one cent in the copy.

```text
Clean copy       rows match: yes   values match: yes
Changed total    rows match: yes   values match: no
```

The example compares every selected field in primary-key order. This is practical for a small fixture. It illustrates a validation problem, without simulating PostgreSQL or a hypervisor restore.

## What I would check in a repeatable drill

1. Record a consistent reference snapshot and the intended recovery point. Comparing with a moving source can create false discrepancies.
2. Restore into an isolated environment with outbound side effects disabled. Keep scheduled jobs, messaging and payments inactive.
3. Compare the expected tables, row counts, constraints and application-specific invariants. For the sample orders, compare totals per order as well as the number of orders.
4. Exercise a read path through the application. A database can contain the right values while the application lacks permission to read them.
5. Record elapsed time, the newest recovered record and any manual steps. Remove the disposable environment after capturing the result.

The last three steps describe the broader acceptance criteria I would use. The Python example checks only the fixture rows and values.
