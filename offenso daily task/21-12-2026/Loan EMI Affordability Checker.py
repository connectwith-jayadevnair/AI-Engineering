salary = float(input("Monthly Salary: "))
emi = float(input("Proposed EMI: "))
if salary <= 0 or emi <= 0:
    print("Salary and EMI must be greater than zero")
else:
    percentage = emi / salary * 100
    print("EMI Percentage:", str(round(percentage, 2)) + "%")
    if emi <= salary * 0.40:
        print("Loan Affordability: Affordable")
    else:
        print("Loan Affordability: Not Affordable")