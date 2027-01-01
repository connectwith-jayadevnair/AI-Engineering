cart = [("Laptop", 55000, 1), ("Mouse", 800, 2), ("USB Cable", 300, 3)]
total = 0
for name, price, qty in cart:
    total += price * qty
print("Total Bill:", total)