username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "admin123":
    print("Login Successful")
    print("Welcome Admin!")
else:
    print("Login Failed")