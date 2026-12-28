"""Simulate a lost acknowledgement with a persistent sender queue."""
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def enqueue(path, event_id):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS pending (id TEXT PRIMARY KEY NOT NULL)")
        db.execute("INSERT INTO pending VALUES (?) ON CONFLICT(id) DO NOTHING", (event_id,))


def deliver(path, receive):
    # Reopen the queue on each attempt, as a restarted worker would.
    with closing(sqlite3.connect(path)) as db, db:
        row = db.execute("SELECT id FROM pending ORDER BY rowid LIMIT 1").fetchone()
        if row is None:
            return False
        receive(row[0])  # A timeout here leaves the event pending.
        db.execute("DELETE FROM pending WHERE id = ?", row)
        return True


def simulate(deduplicate):
    effects = []
    attempts = 0

    def receive(event_id):
        nonlocal attempts
        attempts += 1
        if not deduplicate or event_id not in effects:
            effects.append(event_id)
        if attempts == 1:
            raise TimeoutError("Acknowledgement lost after acceptance")

    with TemporaryDirectory() as directory:
        path = Path(directory) / "queue.sqlite"
        enqueue(path, "sample")
        enqueue(path, "sample")
        try:
            deliver(path, receive)
        except TimeoutError:
            deliver(path, receive)
    return attempts, len(effects)


if __name__ == "__main__":
    for label, enabled in [("Plain receiver", False), ("Idempotent receiver", True)]:
        attempts, effects = simulate(enabled)
        print(f"{label}: {attempts} attempts, {effects} effect{'s' if effects != 1 else ''}")
