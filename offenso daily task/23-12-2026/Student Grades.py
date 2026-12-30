n = int(input("Number of students: "))
for i in range(n):
    total = 0
    fail = 0
    invalid = 0
    for j in range(5):
        mark = int(input("Mark: "))
        if mark < 0 or mark > 100:
            invalid = 1
        elif mark < 40:
            fail = 1
        total = total + mark
    if invalid == 1:
        print("Invalid marks")
    else:
        per = total / 5
        if fail == 1 or per < 50:
            result = "Fail"
            grade = "F"
        else:
            result = "Pass"
            if per >= 90:
                grade = "A+"
            elif per >= 80:
                grade = "A"
            elif per >= 70:
                grade = "B"
            elif per >= 60:
                grade = "C"
            else:
                grade = "D"
        print("Total:", total, "Percentage:", per, "Result:", result, "Grade:", grade)