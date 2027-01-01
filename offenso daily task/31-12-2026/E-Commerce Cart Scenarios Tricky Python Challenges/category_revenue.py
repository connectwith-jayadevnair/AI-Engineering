cart = [
    ("P101", "Wireless Mouse", "Electronics", 800, 2, True),
    ("P102", "Laptop Stand", "Accessories", 1200, 1, True),
    ("P103", "Mechanical Keyboard", "Electronics", 3200, 1, False),
    ("P104", "USB-C Hub", "Accessories", 1200, 2, True),
    ("P105", "Monitor Light", "Electronics", 2400, 1, True),
    ("P106", "Mouse Pad", "Accessories", 400, 3, True),
]



categories = set()
for product in cart:
    categories.add(product[2])

totals = []
for this_category in categories:
    money = 0
    pieces = 0
    for product_id, name, category, price, quantity, in_stock in cart:
        if category == this_category and in_stock:
            money = money + price * quantity
            pieces = pieces + quantity
    if pieces > 0:
        totals.append((-money, this_category, pieces))

totals.sort()

revenue = []
for money, category, pieces in totals:
    revenue.append((category, -money, pieces))

print("4.", revenue)
