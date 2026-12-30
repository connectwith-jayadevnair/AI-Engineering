birth = int(input("Birth Year: "))
current = int(input("Current Year: "))
age = current - birth
if age < 0:
    print("Invalid year")
else:
    print("Age:", age)
    if age < 13:
        print("Access Level: Restricted")
    elif age <= 17:
        print("Access Level: Limited Access")
    else:
        print("Access Level: Full Access")
