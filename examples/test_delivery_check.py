import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from delivery_check import deliver, enqueue, simulate


class DeliveryTests(unittest.TestCase):
    def test_lost_acknowledgement_repeats_effect(self):
        self.assertEqual(simulate(False), (2, 2))

    def test_receiver_recognizes_retry(self):
        self.assertEqual(simulate(True), (2, 1))

    def test_pending_duplicates_coalesce_and_failures_preserve_order(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "queue.sqlite"
            for event in ("first", "first", "second"):
                enqueue(path, event)
            seen = []

            def unavailable(event):
                seen.append(event)
                raise ConnectionError

            with self.assertRaises(ConnectionError):
                deliver(path, unavailable)
            self.assertTrue(deliver(path, seen.append))
            self.assertTrue(deliver(path, seen.append))
            self.assertFalse(deliver(path, seen.append))
            self.assertEqual(seen, ["first", "first", "second"])
