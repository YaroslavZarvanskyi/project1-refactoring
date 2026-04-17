
from dataclasses import dataclass
from typing import List, Dict

# Step 3 & 4: Replace Magic Number with Symbolic Constant
TAX_RATES = {
    "UA": 0.20,
    "US": 0.08
}

DISCOUNT_RATES = {
    "VIP": 0.10,
    "SALE10": 0.10
}

FREE_SHIPPING_THRESHOLD = 1000
STANDARD_SHIPPING_COST = 100
REDUCED_SHIPPING_COST = 50


# Step 3 & 4: Introduce Parameter Object
@dataclass
class Customer:
    first_name: str
    last_name: str
    city: str
    zip_code: str

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    @property
    def full_address(self) -> str:
        return f"{self.city}, {self.zip_code}"


class OrderProcessor:
    """Class for processing and calculating orders."""

    def __init__(self, items: List[Dict], customer: Customer, discount_code: str, country_code: str):
        self.items = items
        self.customer = customer
        self.discount_code = discount_code
        self.country_code = country_code

    # Step 3 & 4: Extract Method
    def calculate_subtotal(self) -> float:
        """Calculates the base price of items."""
        return sum(item['p'] * item['q'] for item in self.items)

    def apply_discounts(self, amount: float) -> float:
        """Applies a discount to the amount."""
        discount = DISCOUNT_RATES.get(self.discount_code, 0)
        return amount * (1 - discount)

    def apply_taxes(self, amount: float) -> float:
        """Adds tax based on the country code."""
        tax_rate = TAX_RATES.get(self.country_code, 0)
        return amount * (1 + tax_rate)

    # Step 3 & 4: Decompose Conditional (Simplifying shipping logic)
    def calculate_shipping(self, total_after_tax: float) -> float:
        """Determines the shipping cost."""
        if total_after_tax > FREE_SHIPPING_THRESHOLD:
            return 0 if self.country_code == "UA" else REDUCED_SHIPPING_COST
        return STANDARD_SHIPPING_COST

    def print_order_summary(self, final_price: float):
        """Prints the order summary information."""
        print(f"Customer: {self.customer.full_name}")
        print(f"Address: {self.customer.full_address}")
        print(f"Total to pay: {final_price:.2f}")

    def execute(self) -> float:
        """Main workflow of the refactored method."""
        subtotal = self.calculate_subtotal()
        after_discount = self.apply_discounts(subtotal)
        total_after_tax = self.apply_taxes(after_discount)

        shipping = self.calculate_shipping(total_after_tax)
        final_price = total_after_tax + shipping

        self.print_order_summary(final_price)
        return final_price


# Step 3 & 4: Rename Method (Entry point for tests)
def process_order(items: List[Dict], customer_data: List[str], discount: str, country: str) -> float:
    """
    Facade function to maintain compatibility with tests.
    Hides the complexity of object creation.
    """
    customer = Customer(
        first_name=customer_data[0],
        last_name=customer_data[1],
        city=customer_data[2],
        zip_code=customer_data[3]
    )

    processor = OrderProcessor(items, customer, discount, country)
    return processor.execute()


# --- DEMONSTRATION BLOCK ---
if __name__ == "__main__":
    print("--- Testing Refactored Code ---")

    # Sample data
    test_items = [{'p': 500, 'q': 2}, {'p': 100, 'q': 1}]
    test_customer_data = ["Ivan", "Ivanov", "Kyiv", "01001"]

    # Running the process
    result = process_order(test_items, test_customer_data, "VIP", "UA")

    print(f"Final returned value: {result}")
    print("--- Test Completed ---")
