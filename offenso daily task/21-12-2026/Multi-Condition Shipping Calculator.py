amount = float(input("Order Amount: "))
premium = input("Premium Member (True/False): ") == "True"
international = input("International (True/False): ") == "True"
if international:
    shipping = 500
elif amount > 3000 or (premium and amount > 1500):
    shipping = 0
else:
    shipping = 100
print("Shipping Charge:", shipping)