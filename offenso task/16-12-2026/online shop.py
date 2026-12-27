product_price = int(input ("Enter product price: "))
quantity = int(input ("Enter quantity: "))
total_cost = product_price * quantity
discount = 0
if total_cost >= 5000:
    discount = 10
else :
    discount = 0

discount_amount = total_cost * discount / 100
payable_amount = total_cost - discount_amount    


print(f"Discount Amount: Rs. {discount_amount}")
print(f"Total Amount: Rs. {total_cost}")
print(f"Payable Amount: Rs. {payable_amount}")

