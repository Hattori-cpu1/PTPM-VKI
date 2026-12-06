import unittest
from src.database import DatabaseRepository

class TestDatabaseRepository(unittest.TestCase):
    def setUp(self):
        self.db = DatabaseRepository(":memory:")

    def test_add_success(self):
        self.assertTrue(self.db.add(1, "User1", "Hello"))

    def test_add_duplicate_id(self):
        self.db.add(1, "User1", "Hello")
        self.assertFalse(self.db.add(1, "User2", "World"))

    def test_add_too_long_name(self):
        with self.assertRaises(ValueError):
            self.db.add(2, "A" * 257, "Hello")

    def test_get_by_id_success(self):
        self.db.add(1, "Alice", "Msg")
        self.assertEqual(self.db.get_by_id(1)['name'], "Alice")

    def test_get_by_id_missing(self):
        self.assertIsNone(self.db.get_by_id(999))

    def test_get_by_name_success(self):
        self.db.add(1, "Alice", "Msg 1")
        self.db.add(2, "Alice", "Msg 2")
        self.assertEqual(len(self.db.get_by_name("Alice")), 2)

    def test_get_by_name_missing(self):
        self.assertEqual(self.db.get_by_name("Bob"), [])

    def test_update_success(self):
        self.db.add(1, "User", "Old")
        self.assertTrue(self.db.update(1, "New"))
        self.assertEqual(self.db.get_by_id(1)['message'], "New")

    def test_update_missing_id(self):
        self.assertFalse(self.db.update(999, "New"))

    def test_delete_success(self):
        self.db.add(1, "User", "Msg")
        self.assertTrue(self.db.delete(1))
        self.assertIsNone(self.db.get_by_id(1))

    def test_delete_missing_id(self):
        self.assertFalse(self.db.delete(999))