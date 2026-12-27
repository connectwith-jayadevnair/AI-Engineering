food_amount = int(input("Enter food amount: "))
delivery_distance = float(input("Enter delivery distance in km: "))
charge = 0

   

if delivery_distance <= 0:
    print("DISTANCE IS NEGATIVE")

elif delivery_distance <= 5 and delivery_distance < 0:
    charge = 30 
else:
    extra_km = delivery_distance - 5
    charge = 30 + (extra_km * 10)

print (f"Delivery charge: {charge}")       

   
