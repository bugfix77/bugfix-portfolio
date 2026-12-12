"""Demo 1: e-commerce cart bug fixes.

Bugs fixed (typical client reports):
1. Items from one customer's cart leak into the next cart
   (mutable default argument shared across calls).
2. Totals drift by a cent (float money math) -> use Decimal.
3. Last page of the product list shows an extra empty page
   (off-by-one in pagination).
"""
from decimal import Decimal, ROUND_HALF_UP
import unittest


def add_item(item, cart=None):
    """Fix 1: never use a mutable default; start a fresh list per call."""
    if cart is None:
        cart = []
    cart.append(item)
    return cart


def cart_total(items):
    """Fix 2: money in Decimal, rounded half-up to cents."""
    total = sum((Decimal(str(i["price"])) * i["qty"] for i in items), Decimal("0"))
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def page_count(total_items, per_page):
    """Fix 3: ceil division without the phantom empty page."""
    if per_page <= 0:
        raise ValueError("per_page must be positive")
    return -(-total_items // per_page)


class TestCartFixes(unittest.TestCase):
    def test_carts_do_not_leak_between_customers(self):
        first = add_item({"sku": "A"})
        second = add_item({"sku": "B"})
        self.assertEqual([i["sku"] for i in first], ["A"])
        self.assertEqual([i["sku"] for i in second], ["B"])

    def test_total_is_exact_to_the_cent(self):
        items = [{"price": 0.1, "qty": 3}, {"price": 19.99, "qty": 1}]
        self.assertEqual(cart_total(items), Decimal("20.29"))

    def test_pagination_has_no_phantom_page(self):
        self.assertEqual(page_count(20, 10), 2)
        self.assertEqual(page_count(21, 10), 3)
        self.assertEqual(page_count(0, 10), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
