# Homelab

I use my homelab to test how services recover from failures. These two experiments use synthetic data and the Python standard library. Run them from the repository root with Python 3.9 or later.

## Can a restore pass a row count check and still be wrong?

```sh
python3 examples/restore_check.py
```

Move one cent from one order to another. The row count and grand total still match, yet both orders are wrong.

## What happens when an acknowledgement gets lost?

```sh
python3 examples/delivery_check.py
```

The receiver processes an event, but the sender never gets the acknowledgement. On retry, a plain receiver acts twice. A receiver that remembers the event ID acts once.

## Run the tests

```sh
python3 -m unittest discover -s examples -v
```

## Notes

[Recovery](notes/recovery.md) · [Event delivery](notes/events.md) · [Service isolation](notes/platform.md) · [DNS and power](notes/continuity.md)
