import unittest
# When you are ready to test the refactored code, change the import to:
# from refactored_code import process_order as function_to_test
from original_code import p_o as function_to_test

class TestOrderProcessing(unittest.TestCase):

    def setUp(self):
        # Default customer data used for most tests
        self.default_customer = ["Ivan", "Ivanov", "Kyiv", "01001"]

    # --- BASIC CALCULATION TESTS ---

    def test_basic_total_no_discount_no_tax(self):
        """1. Calculation without discounts or taxes (non-UA/US country)"""
        items = [{'p': 100, 'q': 2}] # 200 total
        # 200 + 100 (standard shipping) = 300
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 300)

    def test_multiple_items(self):
        """2. Multiple different items in the cart"""
        items = [{'p': 100, 'q': 1}, {'p': 200, 'q': 2}] # 100 + 400 = 500 total
        # 500 + 100 (standard shipping) = 600
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 600)

    # --- DISCOUNT TESTS ---

    def test_vip_discount(self):
        """3. VIP Discount (10%)"""
        items = [{'p': 1000, 'q': 1}] # 1000 -> VIP applies -> 900
        # 900 + 100 (standard shipping) = 1000
        self.assertEqual(function_to_test(items, self.default_customer, "VIP", ""), 1000)

    def test_sale10_discount(self):
        """4. SALE10 Discount (10%)"""
        items = [{'p': 500, 'q': 2}] # 1000 -> SALE10 applies -> 900
        # 900 + 100 (standard shipping) = 1000
        self.assertEqual(function_to_test(items, self.default_customer, "SALE10", ""), 1000)

    def test_unknown_discount(self):
        """5. Unknown discount code (should not affect the price)"""
        items = [{'p': 100, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "GIFT", ""), 200)

    # --- TAX TESTS ---

    def test_ua_tax(self):
        """6. UA Tax (20%)"""
        items = [{'p': 100, 'q': 1}] # 100 + 20% tax = 120
        # 120 + 100 (standard shipping) = 220
        self.assertEqual(function_to_test(items, self.default_customer, "", "UA"), 220)

    def test_us_tax(self):
        """7. US Tax (8%)"""
        items = [{'p': 100, 'q': 1}] # 100 + 8% tax = 108
        # 108 + 100 (standard shipping) = 208
        self.assertEqual(function_to_test(items, self.default_customer, "", "US"), 208)

    # --- SHIPPING TESTS ---

    def test_free_shipping_ua_boundary(self):
        """8. Free shipping in UA (total > 1000)"""
        # (900 * 1) + 20% tax = 1080. Since 1080 > 1000 and country is UA -> shipping is 0
        items = [{'p': 900, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "", "UA"), 1080)

    def test_paid_shipping_ua_boundary(self):
        """9. Paid shipping in UA (total <= 1000)"""
        # 800 + 20% tax = 960. Since 960 <= 1000 -> shipping is 100
        items = [{'p': 800, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "", "UA"), 1060)

    def test_reduced_shipping_us_high_total(self):
        """10. Reduced shipping in US (total > 1000)"""
        # 1000 + 8% tax = 1080. Since 1080 > 1000 and country is not UA -> shipping is 50
        items = [{'p': 1000, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "", "US"), 1130)

    def test_expensive_shipping_low_total(self):
        """11. Standard shipping for small orders"""
        items = [{'p': 10, 'q': 1}] # 10 + 100 shipping = 110
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 110)

    # --- COMPLEX COMBINATIONS ---

    def test_complex_vip_ua_high_total(self):
        """12. VIP + UA Tax + High Total"""
        # 2000 -> VIP (1800) -> Tax UA (2160) -> Shipping 0
        items = [{'p': 2000, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "VIP", "UA"), 2160)

    def test_complex_sale10_us_low_total(self):
        """13. SALE10 + US Tax + Low Total"""
        # 500 -> SALE10 (450) -> Tax US (486) -> Shipping 100 = 586
        items = [{'p': 500, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "SALE10", "US"), 586)

    # --- EDGE CASES AND SPECIAL SCENARIOS ---

    def test_zero_quantity(self):
        """14. Item quantity is 0"""
        items = [{'p': 500, 'q': 0}] # 0 + 100 shipping = 100
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 100)

    def test_zero_price(self):
        """15. Item price is 0 (gift)"""
        items = [{'p': 0, 'q': 10}] # 0 + 100 shipping = 100
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 100)

    def test_empty_items(self):
        """16. Empty cart"""
        items = [] # 0 + 100 shipping = 100
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 100)

    def test_exactly_1000_total_ua(self):
        """17. Exactly 1000 total (boundary check for shipping)"""
        # If result is exactly 1000, it is not > 1000, so shipping should be 100
        items = [{'p': 1000, 'q': 1}]
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 1100)

    def test_large_values(self):
        """18. Handling of large numbers"""
        items = [{'p': 1000000, 'q': 1}] # 1,000,000
        # Result should be significantly higher due to shipping/tax logic
        self.assertTrue(function_to_test(items, self.default_customer, "", "US") > 1000000)

    def test_float_prices(self):
        """19. Prices with floating point numbers"""
        items = [{'p': 99.99, 'q': 1}]
        result = function_to_test(items, self.default_customer, "", "")
        self.assertAlmostEqual(result, 199.99, places=2)

    def test_multiple_identical_items(self):
        """20. Multiple identical items in the list"""
        items = [{'p': 100, 'q': 1}, {'p': 100, 'q': 1}] # 200 total
        self.assertEqual(function_to_test(items, self.default_customer, "", ""), 300)

if __name__ == '__main__':
    # Execute the tests
    unittest.main()
