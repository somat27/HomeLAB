# A backup is only the start of a recovery test

During a migration I restored a PostgreSQL export in isolation and compared row counts table by table. I also restored a full VM backup into a disposable guest. Those checks covered specific backups. They give me no guarantee about the next archive.

## Synthetic SQLite example

Run `python3 examples/restore_check.py` from the repository root. The [example](../examples/restore_check.py) copies two synthetic orders in memory. Each column shows whether the copy matches the source.

```text
Clean copy       rows: yes   sum: yes   per order: yes
Changed total    rows: yes   sum: no    per order: no
Offset changes   rows: yes   sum: yes   per order: no
```

Adding one cent to order 1 changes the sum. Subtracting one cent from order 2 brings it back to 4,250 cents. Both orders are now wrong. Comparing amounts by order ID catches both errors.

## What I would check in a repeatable drill

1. Record a consistent reference snapshot and the intended recovery point. Comparing with a moving source can create false discrepancies.
2. Restore into an isolated environment with outbound side effects disabled. Keep scheduled jobs, messaging and payments inactive.
3. Compare the expected tables, row counts, constraints and application-specific invariants. For the sample orders, compare totals per order as well as the number of orders.
4. Exercise a read path through the application. A database can contain the right values while the application lacks permission to read them.
5. Record elapsed time, the newest recovered record and any manual steps. Remove the disposable environment after capturing the result.
