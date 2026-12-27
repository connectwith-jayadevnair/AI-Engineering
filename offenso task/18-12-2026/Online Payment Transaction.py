balance = float(input("Wallet Balance: "))
amount = float(input("Transaction Amount: "))
if amount <= 0:
    print("Invalid Amount")
elif amount > balance:
    print("Insufficient Balance")
else:
    print("Transaction Successful")
    print("Remaining Balance:", round(balance - amount, 2))