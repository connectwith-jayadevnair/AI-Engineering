start = int(input("Start: "))
end = int(input("End: "))
if start >= end:
    print("Invalid range")
else:
    even = 0
    odd = 0
    prime = 0
    both = 0
    for num in range(start, end + 1):
        if num % 2 == 0:
            print(num, "Even")
            even = even + 1
        else:
            print(num, "Odd")
            odd = odd + 1
        if num % 3 == 0:
            print(num, "Divisible by 3")
        if num % 3 == 0 and num % 5 == 0:
            print(num, "Divisible by 3 and 5")
            both = both + 1
        if num > 1:
            factors = 0
            for d in range(2, num):
                if num % d == 0:
                    factors = factors + 1
            if factors == 0:
                print(num, "Prime")
                prime = prime + 1
    print("Even:", even, "Odd:", odd, "Prime:", prime, "By 3 and 5:", both)
