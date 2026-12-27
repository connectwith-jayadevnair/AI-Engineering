n = int(input("Number of customers: "))
for i in range(n):
    name = input("Name: ")
    age = int(input("Age: "))
    income = float(input("Annual income: "))
    insured = input("Existing insurance (yes/no): ")
    drive = int(input("Driving experience: "))
    if age >= 18 and age <= 60 and income >= 200000 and drive >= 2:
        if age <= 25:
            premium = 15000
        elif age <= 40:
            premium = 10000
        elif age <= 50:
            premium = 12000
        else:
            premium = 18000
        if insured == "yes":
            premium = premium - premium * 10 / 100
        if drive > 10:
            premium = premium - premium * 5 / 100
        if income > 1000000:
            premium = premium + premium * 5 / 100
        print(name, "Eligible. Premium:", premium)
    else:
        print(name, "Not eligible")