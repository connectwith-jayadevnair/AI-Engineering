n = int(input("Number of customers: "))
for i in range(n):
    name = input("Name: ")
    units = int(input("Units: "))
    category = input("domestic or commercial: ")
    if units < 0:
        print("Invalid units")
    elif category == "domestic" or category == "commercial":
        if category == "domestic":
            if units <= 100:
                bill = units * 2
            elif units <= 200:
                bill = 200 + (units - 100) * 3
            elif units <= 300:
                bill = 500 + (units - 200) * 5
            else:
                bill = 1000 + (units - 300) * 7
        else:
            if units <= 100:
                bill = units * 5
            elif units <= 200:
                bill = 500 + (units - 100) * 7
            elif units <= 300:
                bill = 1200 + (units - 200) * 10
            else:
                bill = 2200 + (units - 300) * 12
        if units > 500:
            bill = bill + bill * 5 / 100
        print(name, "Bill:", bill)
    else:
        print("Invalid category")