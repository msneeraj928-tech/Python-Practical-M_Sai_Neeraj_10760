# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 2 - Python Collections, Modules & Functions
# Question Number: 2.1 - Modular Retail Inventory & Billing System (main driver)

import math
import datetime

import billing_utils as bu  # our custom helper module (same folder)

STORE_NAME = "Campus Retail Mart"
PROMO_ITEMS = {"G103", "S202", "E302"}  # set of promotional item codes


def collect_cart(inventory):
    """Keep asking for item code + quantity until the user types 'done'."""
    cart = []  # list of {"code": ..., "qty": ...}
    print("\nEnter an item code and quantity. Type 'list' to see the inventory, 'done' to bill.")
    while True:
        code = input("\nItem code: ").strip().upper()
        if code == "DONE":
            if not cart:
                print("  Cart is empty. Add at least one item first.")
                continue
            return cart
        if code == "LIST":
            bu.show_inventory(inventory)
            continue
        try:
            qty = int(input("Quantity : ").strip())
        except ValueError:
            print("  Quantity must be a whole number.")
            continue
        ok, message = bu.add_to_cart(inventory, cart, code, qty)
        print(("  OK: " if ok else "  ! ") + message)


def print_invoice(inventory, cart):
    now = datetime.datetime.now()
    invoice_no = now.strftime("INV-%Y%m%d-%H%M%S")

    # Line amounts and subtotal
    subtotal = 0.0
    lines = []
    for line in cart:
        item = inventory[line["code"]]
        amount = item["price"] * line["qty"]
        subtotal += amount
        lines.append((line["code"], item, line["qty"], amount))

    # Tiered discount, then GST on the discounted amount of each line
    rate = bu.tiered_discount_rate(subtotal)
    discount = subtotal * rate
    total_gst = 0.0
    width = 74
    print("\n" + "=" * width)
    print(f"{STORE_NAME:^{width}}")
    print(f"{'TAX INVOICE':^{width}}")
    print("=" * width)
    print(f"Invoice No : {invoice_no}")
    print(f"Date/Time  : {now.strftime('%d-%b-%Y %I:%M:%S %p')}")
    print("-" * width)
    print(f"{'Code':<7}{'Item':<24}{'Qty':>4}{'Rate':>10}{'Amount':>12}{'GST':>10}")
    print("-" * width)
    for code, item, qty, amount in lines:
        gst = amount * (1 - rate) * bu.gst_rate(item["category"])
        total_gst += gst
        print(f"{code:<7}{item['name']:<24}{qty:>4}{item['price']:>10.2f}{amount:>12.2f}{gst:>10.2f}")
    print("-" * width)

    grand_total = subtotal - discount + total_gst
    payable = math.ceil(grand_total)  # round up to the next rupee
    print(f"{'Subtotal':<50}{bu.money(subtotal):>24}")
    print(f"{f'Discount ({rate * 100:.0f}%)':<50}{'- ' + bu.money(discount):>24}")
    print(f"{'GST':<50}{'+ ' + bu.money(total_gst):>24}")
    print(f"{'Round-off':<50}{'+ ' + bu.money(payable - grand_total):>24}")
    print("=" * width)
    print(f"{'AMOUNT PAYABLE':<50}{bu.money(payable):>24}")
    print("=" * width)

    # Set operations
    categories = bu.purchased_categories(inventory, cart)
    promo_bought, promo_missed = bu.promo_comparison(cart, PROMO_ITEMS)
    print(f"Unique categories purchased : {', '.join(sorted(categories))}")
    print(f"Promotional items bought    : {', '.join(sorted(promo_bought)) or 'None'}")
    if promo_missed:
        print(f"Promotional items you missed: {', '.join(sorted(promo_missed))}")
    print("Thank you for shopping with us!")


def main():
    inventory = bu.build_inventory()
    print(f"=== {STORE_NAME} - Billing System ===")
    bu.show_inventory(inventory)
    print(f"\nPromotional items this week: {', '.join(sorted(PROMO_ITEMS))}")
    cart = collect_cart(inventory)
    print_invoice(inventory, cart)
    bu.update_stock(inventory, cart)
    print("\nUpdated stock levels:")
    bu.show_inventory(inventory)


if __name__ == "__main__":
    main()
