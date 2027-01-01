cart = [
    ("P101", "Wireless Mouse", "Electronics", 800, 2, True),
    ("P102", "Laptop Stand", "Accessories", 1200, 1, True),
    ("P103", "Mechanical Keyboard", "Electronics", 3200, 1, False),
    ("P104", "USB-C Hub", "Accessories", 1200, 2, True),
    ("P105", "Monitor Light", "Electronics", 2400, 1, True),
    ("P106", "Mouse Pad", "Accessories", 400, 3, True),
]



money_left = 3500

choices = []
for product_id, name, category, price, quantity, in_stock in cart:
    if in_stock:
        choices.append((price * quantity, product_id, name))

choices.sort()

bought = []
for total, product_id, name in choices:
    if total > money_left:
        break  # can't afford this one, so stop
    bought.append((name, total))
    money_left = money_left - total

print("5. Selected:", bought, "Remaining Budget:", money_left)
