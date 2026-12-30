start = int(input("Start: "))
end = int(input("End: "))
if start < 0 or start >= end:
    print("Invalid range")
else:
    count = 0
    for num in range(start, end + 1):
        digits = 0
        temp = num
        for i in range(10):
            if temp > 0:
                digits = digits + 1
                temp = temp // 10
        total = 0
        temp = num
        for i in range(digits):
            total = total + (temp % 10) ** digits
            temp = temp // 10
        if total == num:
            print(num)
            count = count + 1
    print("Count:", count)
