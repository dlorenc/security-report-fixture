import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from notestore import InvalidName, NoteStore


class NoteStoreTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = tmp.name
        self.store = NoteStore(os.path.join(self.base, "notes"))

    def test_save_and_load(self):
        self.store.save("a.txt", "hello")
        self.assertEqual(self.store.load("a.txt"), "hello")

    def test_save_overwrites(self):
        self.store.save("a.txt", "one")
        self.store.save("a.txt", "two")
        self.assertEqual(self.store.load("a.txt"), "two")

    def test_nested_name(self):
        self.store.save("work/today.txt", "standup")
        self.assertEqual(self.store.load("work/today.txt"), "standup")

    def test_unicode(self):
        self.store.save("u.txt", "caf\u00e9")
        self.assertEqual(self.store.load("u.txt"), "caf\u00e9")

    def test_list(self):
        self.store.save("b.txt", "")
        self.store.save("a/c.txt", "")
        self.assertEqual(self.store.list(), [os.path.join("a", "c.txt"), "b.txt"])

    def test_delete(self):
        self.store.save("a.txt", "hello")
        self.store.delete("a.txt")
        self.assertEqual(self.store.list(), [])

    def test_load_missing(self):
        with self.assertRaises(FileNotFoundError):
            self.store.load("missing.txt")

    def test_save_rejects_empty_name(self):
        with self.assertRaises(InvalidName):
            self.store.save("", "x")

    def test_save_rejects_parent_directory(self):
        with self.assertRaises(InvalidName):
            self.store.save("../outside.txt", "x")
        self.assertFalse(os.path.exists(os.path.join(self.base, "outside.txt")))


if __name__ == "__main__":
    unittest.main()
