for i in range(5):
    name = input("Name: ")
    salary = float(input("Basic salary: "))
    exp = int(input("Experience: "))
    rating = int(input("Rating (1-5): "))
    if exp < 0 or rating < 1 or rating > 5:
        print("Invalid input")
    else:
        if rating >= 4:
            if exp >= 10:
                bonus = salary * 20 / 100
            elif exp >= 5:
                bonus = salary * 15 / 100
            else:
                bonus = salary * 10 / 100
        elif rating == 3:
            bonus = salary * 5 / 100
        else:
            bonus = 0
        print(name, "Basic:", salary, "Bonus:", bonus, "Final:", salary + bonus)