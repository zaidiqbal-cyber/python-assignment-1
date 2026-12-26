stored_username = "admin"
stored_password = "1234"

username = input("Enter username: ")
password = input("Enter password: ")

if username != stored_username:
    print("User not found")
elif password != stored_password:
    print("Wrong password")
else:
    print("Login successful")