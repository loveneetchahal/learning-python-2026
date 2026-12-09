"""Tests for contacts_manager.py. Run: python test_contacts.py"""
import csv, os, tempfile, unittest
import contacts_manager as cm


def sample():
    return {
        "John Doe": {"phone": "1234567890", "email": "john@example.com", "address": None,
                     "group": "Friends", "created_at": cm.now(), "updated_at": cm.now()},
        "Johnny Appleseed": {"phone": "5551234567", "email": None, "address": "789 Orchard Rd",
                             "group": "Family", "created_at": cm.now(), "updated_at": cm.now()},
        "Jane Smith": {"phone": "0987654321", "email": "jane@example.com", "address": None,
                       "group": "Work", "created_at": cm.now(), "updated_at": cm.now()},
    }


class TestValidation(unittest.TestCase):
    def test_phone_valid_formats(self):
        self.assertEqual(cm.validate_phone("+1 (234) 567-8900"), (True, "12345678900"))
        self.assertTrue(cm.validate_phone("1234567890")[0])

    def test_phone_invalid(self):
        for p in ("123", "abc", "", "1" * 16, None):
            self.assertFalse(cm.validate_phone(p)[0])

    def test_email(self):
        self.assertTrue(cm.validate_email("a.b@site.co"))
        for e in ("bad", "a@b", "@x.com", ""):
            self.assertFalse(cm.validate_email(e))

    def test_name(self):
        self.assertTrue(cm.validate_name("Al"))
        self.assertFalse(cm.validate_name("   "))
        self.assertFalse(cm.validate_name("123"))
        self.assertEqual(cm.clean_name("  jOHN   doe "), "John Doe")


class TestSearch(unittest.TestCase):
    def test_partial_case_insensitive(self):
        self.assertEqual(set(cm.search_contacts(sample(), "JOHN")), {"John Doe", "Johnny Appleseed"})

    def test_no_match(self):
        self.assertEqual(cm.search_contacts(sample(), "zzz"), {})

    def test_by_phone(self):
        self.assertEqual(list(cm.search_by_phone(sample(), "555-123")), ["Johnny Appleseed"])
        self.assertEqual(cm.search_by_phone(sample(), "abc"), {})


class TestFiles(unittest.TestCase):
    def test_save_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "c.json")
            data = sample()
            self.assertTrue(cm.save_to_file(data, p))
            self.assertEqual(cm.load_from_file(p), data)

    def test_missing_and_corrupt(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(cm.load_from_file(os.path.join(t, "none.json")), {})
            bad = os.path.join(t, "bad.json")
            open(bad, "w").write("{not json")
            self.assertEqual(cm.load_from_file(bad), {})

    def test_csv_export(self):
        with tempfile.TemporaryDirectory() as t:
            p = os.path.join(t, "o.csv")
            self.assertTrue(cm.export_to_csv(sample(), p))
            rows = list(csv.DictReader(open(p, encoding="utf-8")))
            self.assertEqual(len(rows), 3)
            self.assertFalse(cm.export_to_csv({}, p))

    def test_backup(self):
        with tempfile.TemporaryDirectory() as t:
            src, dst = os.path.join(t, "a.json"), os.path.join(t, "b.json")
            self.assertFalse(cm.backup_file(src, dst))
            cm.save_to_file(sample(), src)
            self.assertTrue(cm.backup_file(src, dst))
            self.assertTrue(os.path.exists(dst))


class TestStats(unittest.TestCase):
    def test_statistics(self):
        s = cm.get_statistics(sample())
        self.assertEqual(s["total"], 3)
        self.assertEqual(s["by_group"], {"Friends": 1, "Family": 1, "Work": 1})
        self.assertEqual(s["recent"], 3)

    def test_group_normalize(self):
        self.assertEqual(cm.normalize_group("work"), "Work")
        self.assertEqual(cm.normalize_group("xyz"), "Other")


if __name__ == "__main__":
    unittest.main(verbosity=2)