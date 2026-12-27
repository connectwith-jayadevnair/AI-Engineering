n = int(input("Number of products: "))
cart = 0
for i in range(n):
    name = input("Product name: ")
    price = float(input("Price: "))
    qty = int(input("Quantity: "))
    if price > 0 and qty > 0:
        print(name, "Total:", price * qty)
        cart = cart + price * qty
    else:
        print("Invalid input")
member = input("Member (yes/no): ")
if cart >= 10000:
    discount = cart * 20 / 100
elif cart >= 5000:
    discount = cart * 15 / 100
elif cart >= 2000:
    discount = cart * 10 / 100
else:
    discount = 0
if member == "yes":
    extra = (cart - discount) * 5 / 100
else:
    extra = 0
print("Cart:", cart, "Discount:", discount, "Member discount:", extra)
print("Final amount:", cart - discount - extra)