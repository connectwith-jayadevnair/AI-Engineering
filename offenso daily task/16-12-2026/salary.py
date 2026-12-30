Basic_Salary = int(input("ENTER THE SALARY: "))
bonus = 0
if Basic_Salary > 50000:
    bonus = 20
elif Basic_Salary >= 30000 and Basic_Salary <= 50000 :
    bonus = 10

else:
    bonus = 5

Bonus_amount = Basic_Salary * bonus / 100
Total_amount = Basic_Salary + Bonus_amount
print(f"Basic Salary: {Basic_Salary}" 
       f"Bonus amount: {Bonus_amount}"
       f"TOTAL AMOUNT: {Total_amount}")        
