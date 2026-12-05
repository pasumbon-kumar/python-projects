"""Project 2: Secure Login and Registration System.

Uses only Python's standard library. Passwords and recovery PINs are stored
as salted PBKDF2 hashes, never as plain text.
"""
import hashlib
import hmac
import json
import os
import secrets
from pathlib import Path

DATA_FILE = Path(__file__).with_name("users.json")
ITERATIONS = 200_000


def load_users():
    if not DATA_FILE.exists():
        return {}
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        print("Could not read the user database.")
        return {}


def save_users(users):
    temp_file = DATA_FILE.with_suffix(".tmp")
    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)
    os.replace(temp_file, DATA_FILE)


def hash_secret(secret, salt=None):
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", secret.encode("utf-8"), salt, ITERATIONS
    )
    return salt.hex(), digest.hex()


def verify_secret(secret, saved_salt, saved_hash):
    _, candidate = hash_secret(secret, bytes.fromhex(saved_salt))
    return hmac.compare_digest(candidate, saved_hash)


def register(users):
    print("\n--- Create account ---")
    username = input("Choose username: ").strip().lower()
    if not username or len(username) < 3:
        print("Username must contain at least 3 characters.")
        return
    if username in users:
        print("That username already exists.")
        return

    password = input("Create password (at least 8 characters): ")
    if len(password) < 8:
        print("Password is too short.")
        return
    recovery_pin = input("Create a 4-8 digit recovery PIN: ").strip()
    if not recovery_pin.isdigit() or not 4 <= len(recovery_pin) <= 8:
        print("Recovery PIN must contain 4 to 8 digits.")
        return

    password_salt, password_hash = hash_secret(password)
    pin_salt, pin_hash = hash_secret(recovery_pin)
    users[username] = {
        "password_salt": password_salt,
        "password_hash": password_hash,
        "pin_salt": pin_salt,
        "pin_hash": pin_hash,
    }
    save_users(users)
    print("Account created successfully!")


def login(users):
    print("\n--- Login ---")
    username = input("Username: ").strip().lower()
    password = input("Password: ")
    account = users.get(username)
    if account and verify_secret(
        password, account["password_salt"], account["password_hash"]
    ):
        print(f"Welcome, {username}! Login successful.")
    else:
        print("Invalid username or password.")


def reset_password(users):
    print("\n--- Reset password ---")
    username = input("Username: ").strip().lower()
    account = users.get(username)
    if not account:
        print("Account not found.")
        return

    pin = input("Recovery PIN: ").strip()
    if not verify_secret(pin, account["pin_salt"], account["pin_hash"]):
        print("Incorrect recovery PIN.")
        return

    new_password = input("New password (at least 8 characters): ")
    if len(new_password) < 8:
        print("Password is too short.")
        return

    salt, digest = hash_secret(new_password)
    account["password_salt"] = salt
    account["password_hash"] = digest
    save_users(users)
    print("Password reset successfully!")


def main():
    users = load_users()
    while True:
        print("\n===== SECURE LOGIN SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Reset password")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register(users)
        elif choice == "2":
            login(users)
        elif choice == "3":
            reset_password(users)
        elif choice == "4":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
