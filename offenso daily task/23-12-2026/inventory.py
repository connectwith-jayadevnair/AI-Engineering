n = int(input("Number of products: "))
value = 0
out = 0
low = 0
ok = 0
for i in range(n):
    name = input("Product name: ")
    stock = int(input("Stock: "))
    minimum = int(input("Minimum level: "))
    price = float(input("Price: "))
    if stock < 0 or minimum < 0 or price <= 0:
        print("Invalid input")
    else:
        if stock == 0:
            print(name, "Out of stock. Need:", minimum)
            out = out + 1
        elif stock < minimum:
            print(name, "Below minimum. Need:", minimum - stock)
            low = low + 1
        else:
            print(name, "Sufficient")
            ok = ok + 1
        value = value + stock * price
print("Total value:", value)
print("Out:", out, "Low:", low, "Sufficient:", ok)
