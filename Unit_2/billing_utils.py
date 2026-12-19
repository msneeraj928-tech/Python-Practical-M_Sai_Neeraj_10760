# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 2 - Python Collections, Modules & Functions
# Question Number: 2.1 - Helper module (billing_utils.py) for the Retail Billing System

"""Helper functions for the Modular Retail Inventory & Billing System."""

# GST rate per category and tiered discount slabs (minimum subtotal, discount rate)
GST_RATES = {"Grocery": 0.05, "Stationery": 0.12, "Electronics": 0.18}
DISCOUNT_SLABS = ((5000, 0.10), (2000, 0.05), (1000, 0.02))  # checked high -> low


def build_inventory():
    """Nested dictionary: code -> {name, price, stock, category}."""
    return {
        "G101": {"name": "Basmati Rice 1kg", "price": 120.0, "stock": 50, "category": "Grocery"},
        "G102": {"name": "Toor Dal 1kg", "price": 150.0, "stock": 40, "category": "Grocery"},
        "G103": {"name": "Olive Oil 1L", "price": 520.0, "stock": 20, "category": "Grocery"},
        "S201": {"name": "Notebook A4", "price": 60.0, "stock": 100, "category": "Stationery"},
        "S202": {"name": "Gel Pen (Pack of 10)", "price": 85.0, "stock": 80, "category": "Stationery"},
        "S203": {"name": "Desk Organizer", "price": 350.0, "stock": 15, "category": "Stationery"},
        "E301": {"name": "USB Cable", "price": 199.0, "stock": 30, "category": "Electronics"},
        "E302": {"name": "Wireless Mouse", "price": 799.0, "stock": 12, "category": "Electronics"},
        "E303": {"name": "Earphones", "price": 1299.0, "stock": 10, "category": "Electronics"},
    }


def money(amount):
    """Format a number as currency text."""
    return f"Rs. {amount:,.2f}"


def show_inventory(inventory):
    print(f"\n{'Code':<7}{'Item':<24}{'Category':<13}{'Price':>10}{'Stock':>7}")
    print("-" * 61)
    for code, item in inventory.items():
        print(f"{code:<7}{item['name']:<24}{item['category']:<13}{item['price']:>10.2f}{item['stock']:>7}")


def add_to_cart(inventory, cart, code, qty):
    """Validate and add an item to the cart (a list). Returns (ok, message)."""
    if code not in inventory:
        return False, f"Unknown item code '{code}'."
    if qty <= 0:
        return False, "Quantity must be at least 1."
    existing = next((line for line in cart if line["code"] == code), None)
    already = existing["qty"] if existing else 0
    stock = inventory[code]["stock"]
    if qty + already > stock:
        return False, f"Only {stock} in stock ({already} already in your cart)."
    if existing:
        existing["qty"] += qty
    else:
        cart.append({"code": code, "qty": qty})
    return True, f"Added {qty} x {inventory[code]['name']}."


def tiered_discount_rate(subtotal):
    """Return the discount rate for the subtotal using the slab table."""
    for minimum, rate in DISCOUNT_SLABS:
        if subtotal >= minimum:
            return rate
    return 0.0


def gst_rate(category):
    return GST_RATES.get(category, 0.18)


def purchased_categories(inventory, cart):
    """Set of unique categories present in the cart."""
    return {inventory[line["code"]]["category"] for line in cart}


def promo_comparison(cart, promo_codes):
    """Compare purchased item codes with promotional item codes using set operations."""
    bought = {line["code"] for line in cart}
    return bought & promo_codes, promo_codes - bought  # (promo bought, promo missed)


def update_stock(inventory, cart):
    """Reduce stock after the sale is confirmed."""
    for line in cart:
        inventory[line["code"]]["stock"] -= line["qty"]
