import hashlib
import os

USER_FILE = "users.txt"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def user_exists(username):
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, "r") as f:
        for line in f:
            stored_user = line.strip().split(":")[0]
            if stored_user == username:
                return True
    return False

def signup(username, password):
    if user_exists(username):
        print("Username already exists!")
        return

    hashed = hash_password(password)
    with open(USER_FILE, "a") as f:
        f.write(f"{username}:{hashed}\n")
    print("Signup successful!")

def login(username, password):
    if not os.path.exists(USER_FILE):
        print("No users found. Please sign up first.")
        return

    hashed = hash_password(password)
    with open(USER_FILE, "r") as f:
        for line in f:
            stored_user, stored_hash = line.strip().split(":")
            if stored_user == username and stored_hash == hashed:
                print("Login successful!")
                return
    print("Invalid username or password")

if __name__ == "__main__":
    print("1. Signup")
    print("2. Login")
    choice = input("Choose: ")

    if choice == "1":
        user = input("Choose username: ")
        pwd = input("Choose password: ")
        signup(user, pwd)

    elif choice == "2":
        user = input("Enter username: ")
        pwd = input("Enter password: ")
        login(user, pwd)
