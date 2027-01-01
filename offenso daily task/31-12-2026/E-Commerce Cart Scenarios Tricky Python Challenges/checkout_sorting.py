cart = [
    ("P101", "Wireless Mouse", "Electronics", 800, 2, True),
    ("P102", "Laptop Stand", "Accessories", 1200, 1, True),
    ("P103", "Mechanical Keyboard", "Electronics", 3200, 1, False),
    ("P104", "USB-C Hub", "Accessories", 1200, 2, True),
    ("P105", "Monitor Light", "Electronics", 2400, 1, True),
    ("P106", "Mouse Pad", "Accessories", 400, 3, True),
]



available = []
sold_out = []

for product_id, name, category, price, quantity, in_stock in cart:
    # minus total so that the bigger amount comes first
    row = (-price * quantity, name, in_stock)
    if in_stock:
        available.append(row)
    else:
        sold_out.append(row)

available.sort()
sold_out.sort()

checkout = []
for total, name, in_stock in available + sold_out:
    checkout.append((name, -total, in_stock))

print("1.", checkout)
