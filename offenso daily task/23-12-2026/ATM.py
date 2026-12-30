balance = 50000
dep = 0
wd = 0
success = 0
failed = 0
n = int(input("Number of transactions: "))
for i in range(n):
    kind = input("deposit or withdrawal: ")
    amount = float(input("Amount: "))
    if kind == "deposit":
        if amount > 0 and amount <= 50000:
            balance = balance + amount
            dep = dep + amount
            success = success + 1
        else:
            print("Invalid amount")
            failed = failed + 1
    elif kind == "withdrawal":
        if amount >= 100 and amount <= 20000 and amount % 100 == 0 and amount <= balance:
            balance = balance - amount
            wd = wd + amount
            success = success + 1
        else:
            print("Withdrawal rejected")
            failed = failed + 1
    else:
        print("Invalid type")
        failed = failed + 1
print("Balance:", balance, "Deposits:", dep, "Withdrawals:", wd)
print("Success:", success, "Failed:", failed)