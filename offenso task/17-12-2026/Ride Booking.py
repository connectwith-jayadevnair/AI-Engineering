
age = int(input("Age: "))
payment = input("Payment Verified (True/False): ") == "True"
account = input("Account Verified (True/False): ") == "True"
if age >= 18 and payment and account:
    print("Ride Booking Status: Allowed")
else:
    print("Ride Booking Status: Not Allowed")
    if age < 18:
        print("Reason: Age Below 18")
    elif not payment:
        print("Reason: Payment Verification Pending")
    else:
        print("Reason: Account Verification Pending")