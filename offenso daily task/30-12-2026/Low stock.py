inventory = [("SKU-01", 45), ("SKU-02", 5), ("SKU-03", 0), ("SKU-04", 12)]
low_stock = []
for sku, qty in inventory:
    if qty < 10:
        low_stock.append((sku, qty))
print(low_stock)