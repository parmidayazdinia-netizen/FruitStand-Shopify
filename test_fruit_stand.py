import unittest

from fruit_stand import FruitStand


class FruitStandTests(unittest.TestCase):
    def setUp(self):
        self.stand = FruitStand()

    def test_starts_with_zero_of_each_fruit(self):
        self.assertEqual(self.stand.get_inventory(), {"apple": 0, "orange": 0})

    def test_stands_have_independent_inventory_and_cash(self):
        second_stand = FruitStand()
        self.stand.buy_fruit("apple", 1)
        self.assertEqual(second_stand.get_inventory(), {"apple": 0, "orange": 0})
        self.assertEqual(second_stand.get_balance_cents(), 10_000)
        self.assertEqual(self.stand.get_balance_cents(), 9_900)

    def test_editing_snapshot_leaves_stock_unchanged(self):
        self.stand.buy_fruit("apple", 1)
        snapshot = self.stand.get_inventory()
        snapshot["apple"] = 0
        self.assertEqual(self.stand.get_inventory(), {"apple": 1, "orange": 0})

    def test_purchases_add_to_existing_stock(self):
        self.stand.buy_fruit("apple", 3)
        self.assertEqual(self.stand.get_inventory(), {"apple": 3, "orange": 0})
        self.stand.buy_fruit("orange", 2)
        self.assertEqual(self.stand.get_inventory(), {"apple": 3, "orange": 2})
        self.stand.buy_fruit("apple", 1)
        self.assertEqual(self.stand.get_inventory(), {"apple": 4, "orange": 2})

    def test_sales_reduce_stock_and_allow_selling_the_last_fruit(self):
        self.stand.buy_fruit("apple", 3)
        self.stand.buy_fruit("orange", 2)
        self.stand.sell_fruit("apple", 1)
        self.assertEqual(self.stand.get_inventory(), {"apple": 2, "orange": 2})
        self.stand.sell_fruit("orange", 2)
        self.assertEqual(self.stand.get_inventory(), {"apple": 2, "orange": 0})

    def test_supplier_costs_and_sale_prices_in_cents(self):
        self.assertEqual(self.stand.get_balance_cents(), 10_000)
        self.stand.buy_fruit("apple", 3)
        self.assertEqual(self.stand.get_balance_cents(), 9_700)
        self.stand.buy_fruit("orange", 2)
        self.assertEqual(self.stand.get_balance_cents(), 9_300)
        self.stand.sell_fruit("apple", 1)
        self.assertEqual(self.stand.get_balance_cents(), 9_500)
        self.stand.sell_fruit("orange", 2)
        self.assertEqual(self.stand.get_balance_cents(), 10_100)
        self.assertIsInstance(self.stand.get_balance_cents(), int)
        self.assertEqual(self.stand.get_inventory(), {"apple": 2, "orange": 0})

    def test_spending_the_full_balance_and_reusing_sale_proceeds(self):
        self.stand.buy_fruit("orange", 50)
        self.assertEqual(self.stand.get_balance_cents(), 0)
        self.assertEqual(self.stand.get_inventory(), {"apple": 0, "orange": 50})

        with self.assertRaises(ValueError):
            self.stand.buy_fruit("apple", 1)
        self.assertEqual(self.stand.get_balance_cents(), 0)
        self.assertEqual(self.stand.get_inventory(), {"apple": 0, "orange": 50})

        self.stand.sell_fruit("orange", 1)
        self.assertEqual(self.stand.get_balance_cents(), 300)
        self.stand.buy_fruit("apple", 3)
        self.assertEqual(self.stand.get_balance_cents(), 0)
        self.assertEqual(self.stand.get_inventory(), {"apple": 3, "orange": 49})

    def test_purchase_exceeding_a_positive_balance_is_rejected_in_full(self):
        inventory_before = self.stand.get_inventory()
        balance_before = self.stand.get_balance_cents()
        with self.assertRaises(ValueError):
            self.stand.buy_fruit("orange", 51)
        self.assertEqual(self.stand.get_inventory(), inventory_before)
        self.assertEqual(self.stand.get_balance_cents(), balance_before)

    def test_overselling_preserves_inventory_and_cash(self):
        self.stand.buy_fruit("apple", 2)
        self.stand.buy_fruit("orange", 4)
        inventory_before = self.stand.get_inventory()
        balance_before = self.stand.get_balance_cents()
        with self.assertRaises(ValueError):
            self.stand.sell_fruit("apple", 3)
        self.assertEqual(self.stand.get_inventory(), inventory_before)
        self.assertEqual(self.stand.get_balance_cents(), balance_before)

    def test_invalid_arguments_preserve_inventory_and_cash(self):
        self.stand.buy_fruit("apple", 3)
        self.stand.buy_fruit("orange", 2)
        invalid_cases = [
            ("apple", 0, ValueError),
            ("apple", -1, ValueError),
            ("pear", 1, ValueError),
            ("apple", 1.5, TypeError),
            ("apple", "2", TypeError),
            ("apple", True, TypeError),
            ("apple", False, TypeError),
            (7, 1, TypeError),
        ]
        for operation in (self.stand.buy_fruit, self.stand.sell_fruit):
            for fruit, amount, expected_error in invalid_cases:
                with self.subTest(operation=operation.__name__, fruit=fruit, amount=amount):
                    inventory_before = self.stand.get_inventory()
                    balance_before = self.stand.get_balance_cents()
                    with self.assertRaises(expected_error):
                        operation(fruit, amount)
                    self.assertEqual(self.stand.get_inventory(), inventory_before)
                    self.assertEqual(self.stand.get_balance_cents(), balance_before)
