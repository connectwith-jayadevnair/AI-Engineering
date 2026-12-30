amount = float(input("Purchase Amount: "))
premium = input("Premium Member (True/False): ") == "True"
coupon = input("Coupon Available (True/False): ") == "True"
if (amount > 2000 and premium) or coupon:
    print("Discount Eligible: True")
else:
    print("Discount Eligible: False")