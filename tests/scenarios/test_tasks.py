import unittest

from tasks import list_tasks


class ListTests(unittest.TestCase):
    def test_default(self):
        self.assertEqual([1, 2, 3, 4], [t["id"] for t in list_tasks()])

    def test_active(self):
        self.assertEqual([1, 3], [t["id"] for t in list_tasks(True)])
