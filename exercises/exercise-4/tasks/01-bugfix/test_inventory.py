import unittest

from inventory import low_stock


class TestLowStock(unittest.TestCase):
    def test_public_example(self):
        items = [
            {"name": "pen", "quantity": 2},
            {"name": "paper", "quantity": 1},
            {"name": "ink", "quantity": 5},
        ]
        self.assertEqual(low_stock(items, 2), ["paper", "pen"])


if __name__ == "__main__":
    unittest.main()
