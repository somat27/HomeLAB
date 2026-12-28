"""Demonstrate the limits of row counts with synthetic orders."""
import sqlite3
from contextlib import closing


def seed(db):
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, cents INTEGER NOT NULL)")
    db.executemany("INSERT INTO orders VALUES (?, ?)", [(1, 1500), (2, 2750)])
    db.commit()


def compare(source, restored):
    query = "SELECT id, cents FROM orders ORDER BY id"
    expected = source.execute(query).fetchall()
    actual = restored.execute(query).fetchall()
    return len(expected) == len(actual), expected == actual


def report(label, result):
    count, values = ("yes" if flag else "no" for flag in result)
    print(f"{label:17}rows match: {count}   values match: {values}")


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as source, closing(
        sqlite3.connect(":memory:")
    ) as restored:
        seed(source)
        source.backup(restored)
        report("Clean copy", compare(source, restored))
        restored.execute("UPDATE orders SET cents = cents + 1 WHERE id = 1")
        report("Changed total", compare(source, restored))
