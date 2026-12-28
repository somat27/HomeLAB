"""Demonstrate the limits of counts and sums with synthetic orders."""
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
    expected_sum = sum(cents for _, cents in expected)
    actual_sum = sum(cents for _, cents in actual)
    return len(expected) == len(actual), expected_sum == actual_sum, expected == actual


def report(label, result):
    count, total, values = ("yes" if flag else "no" for flag in result)
    print(f"{label:17}rows: {count}   sum: {total:3}   per order: {values}")


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as source, closing(
        sqlite3.connect(":memory:")
    ) as restored:
        seed(source)
        source.backup(restored)
        report("Clean copy", compare(source, restored))
        restored.execute("UPDATE orders SET cents = cents + 1 WHERE id = 1")
        report("Changed total", compare(source, restored))
        restored.execute("UPDATE orders SET cents = cents - 1 WHERE id = 2")
        report("Offset changes", compare(source, restored))
