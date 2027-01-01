scans = [
    ("P101", "Wireless Mouse", 1),
    ("P102", "Laptop Stand", 1),
    ("P101", "Wireless Mouse", 2),
    ("P106", "Mouse Pad", 1),
    ("P102", "Laptop Stand", 3),
]

how_many = {}
for product_id, name, quantity in scans:
    item = (product_id, name)
    how_many[item] = how_many.get(item, 0) + quantity

counted = []
for (product_id, name), quantity in how_many.items():
    counted.append((-quantity, product_id, name))

counted.sort()

merged = []
for quantity, product_id, name in counted:
    merged.append((product_id, name, -quantity))

print("3.", merged)
