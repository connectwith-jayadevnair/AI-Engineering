age = int(input("Age: "))
salary = float(input("Monthly Salary: "))
credit = int(input("Credit Score: "))
emi = float(input("Existing EMI: "))
if 21 <= age <= 60 and salary >= 25000 and credit >= 700 and emi <= salary * 0.40:
    print("Loan Eligibility: Approved")
else:
    print("Loan Eligibility: Rejected")