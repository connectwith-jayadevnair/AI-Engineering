minutes = int(input("Parking Duration: "))
if minutes < 0:
    print("Invalid duration")
else:
    if minutes <= 30:
        fee = 0
    elif minutes <= 60:
        fee = 20
    elif minutes <= 120:
        fee = 40
    else:
        extra = minutes - 120
        extra_hours = extra // 60
        if extra % 60 > 0:
            extra_hours = extra_hours + 1
        fee = 40 + extra_hours * 30
    print("Parking Fee:", fee)