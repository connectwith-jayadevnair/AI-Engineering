cart = [
    ("P101", "Wireless Mouse", "Electronics", 800, 2, True),
    ("P102", "Laptop Stand", "Accessories", 1200, 1, True),
    ("P103", "Mechanical Keyboard", "Electronics", 3200, 1, False),
    ("P104", "USB-C Hub", "Accessories", 1200, 2, True),
    ("P105", "Monitor Light", "Electronics", 2400, 1, True),
    ("P106", "Mouse Pad", "Accessories", 400, 3, True),
]


prices = []

for product_id, name, category, price, quantity, in_stock in cart:
    total = float(price * quantity)
    if category == "Electronics" and in_stock:
        total = total * 0.8
    prices.append((-total, product_id, name))

prices.sort()

sale_list = []
for total, product_id, name in prices:
    sale_list.append((product_id, name, -total))

print("2.", sale_list)
