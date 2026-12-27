balance = int(input("Account Balance: "))
amount = int(input("Withdrawal Amount: "))
if amount <= 0:
    print("Amount must be greater than zero")
elif amount % 100 != 0:
    print("Amount must be a multiple of 100")
elif amount > balance:
    print("Insufficient Balance")
else:
    print("Withdrawal Successful")
    print(f"Remaining Balance: {balance - amount}")