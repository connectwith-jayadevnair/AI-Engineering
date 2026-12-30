password = input("Password: ")
has_upper = password != password.lower()
has_digit = any(char.isdigit() for char in password)
if len(password) >= 8 and has_upper and has_digit and password != "password123":
    print("Password Status: Valid")
else:
    print("Password Status: Invalid")