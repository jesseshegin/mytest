"""
Day 38 - Automated testing
You will learn: writing tests with unittest, fixtures and mocks.
Run this file to run the tests. Add -v to see each one by name.
"""

import unittest
from unittest.mock import Mock


# ----- the code we want to test -----
class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add(self, name, price, quantity=1):
        if price < 0 or quantity < 1:
            raise ValueError("invalid price or quantity")
        _, old_quantity = self.items.get(name, (price, 0))
        self.items[name] = (price, old_quantity + quantity)

    def total(self, discount=0):
        subtotal = sum(price * qty for price, qty in self.items.values())
        return round(subtotal * (1 - discount / 100), 2)

    def checkout(self, payment_service):
        if not self.items:
            raise ValueError("cart is empty")
        return payment_service.charge(self.total())


# ----- the tests -----
class ShoppingCartTests(unittest.TestCase):
    def setUp(self):
        """Runs before every test, so each one starts fresh."""
        self.cart = ShoppingCart()

    def test_new_cart_costs_nothing(self):
        self.assertEqual(self.cart.total(), 0)

    def test_adding_same_item_increases_quantity(self):
        self.cart.add("pen", 2)
        self.cart.add("pen", 2, quantity=3)
        self.assertEqual(self.cart.items["pen"], (2, 4))

    def test_discounts(self):
        self.cart.add("book", 20)
        for discount, expected in [(0, 20), (10, 18), (100, 0)]:
            with self.subTest(discount=discount):
                self.assertEqual(self.cart.total(discount), expected)

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            self.cart.add("pen", -1)

    def test_checkout_charges_the_total(self):
        # A mock stands in for the real service: no money moves in a test.
        service = Mock()
        service.charge.return_value = "ok"
        self.cart.add("book", 20)
        self.assertEqual(self.cart.checkout(service), "ok")
        service.charge.assert_called_once_with(20)


if __name__ == "__main__":
    unittest.main()

# YOUR TURN
# 1. Add a remove(name) method. Write its test FIRST, then the code.
# 2. Break total() on purpose and see which tests fail.
# 3. Install pytest and run: pytest day_38_testing.py
