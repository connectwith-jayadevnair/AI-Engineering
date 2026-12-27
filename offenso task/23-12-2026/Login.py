logged = 0
for i in range(3):
    if logged == 0:
        user = input("Username: ")
        pwd = input("Password: ")
        if user == "admin" and pwd == "Admin@123":
            print("Login successful")
            logged = 1
        elif user == "admin":
            print("Invalid password")
        elif pwd == "Admin@123":
            print("Invalid username")
        else:
            print("Invalid username and password")
if logged == 0:
    print("Account locked")