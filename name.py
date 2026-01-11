# Simple Login System
USERNAME = "admin"
PASSWORD = "1234"

def login():
    print("\n--- Login ---")
    user = input("Username: ")
    pwd = input("Password: ")

    if user == USERNAME and pwd == PASSWORD:
        print("Login successful!\n")
        return True
    else:
        print("Invalid credentials!\n")
        return False
