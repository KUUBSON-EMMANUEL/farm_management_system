# auth.py - Handles user login

import data

def login():
    print("\n===== 🌾 Farm Management System =====")
    print("           Please Login")
    print("=====================================")

    attempts = 3  # Allow 3 login tries

    while attempts > 0:
        username = input("Username: ")
        password = input("Password: ")

        # Check if username and password match any user
        for user in data.users:
            if user["username"] == username and user["password"] == password:
                data.current_user = user  # Store logged-in user
                print(f"\n✅ Welcome, {username}! You are logged in as: {user['role'].upper()}")
                return True

        attempts -= 1
        print(f"❌ Invalid credentials. {attempts} attempt(s) remaining.")

    print("🔒 Too many failed attempts. Exiting...")
    return False