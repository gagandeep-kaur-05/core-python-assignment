#1. ecommerce_cart.py

def calculate_total(cart_items):
    """
    Calculate total price of cart items.
    Apply 10% discount if more than 5 items.
    """
    if not cart_items:
        return 0

    total = sum(cart_items.values())

    if len(cart_items) > 5:
        total *= 0.9  # Apply 10% discount

    return total


if __name__ == "__main__":
    cart_items = {
        'Laptop': 50000,
        'Headphones': 2000,
        'Mouse': 500,
        'Keyboard': 1500
    }

    total_price = calculate_total(cart_items)

    if total_price == 0:
        print("Cart is empty")
    else:
        print(f"Total Price: {total_price}")
