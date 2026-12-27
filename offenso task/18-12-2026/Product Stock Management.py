stock = int(input("Available Stock: "))
requested = int(input("Requested Quantity: "))
if requested <= 0:
    print("Invalid Quantity")
elif requested > stock:
    print("Insufficient Stock")
else:
    print("Order Confirmed")
    print("Remaining Stock:", stock - requested)