# Project 2 – Secure Login and Registration System

A beginner-friendly command-line Python project that demonstrates account
registration, login, password reset, and basic secure credential storage.

## Features
- Create an account with a unique username
- Login using username and password
- Reset a password using a recovery PIN
- Store credentials in a local JSON file
- Hash passwords and recovery PINs with salted PBKDF2-HMAC-SHA256
- Compare hashes using constant-time comparison

## Requirements
- Python 3.8 or newer
- No third-party packages required

## Run
Open a terminal in this folder and run:

```bash
python main.py
```

On Android, open the folder in a Python app such as Pydroid 3 and run
`main.py`.

## How to test
1. Select **1** and register a username, password, and recovery PIN.
2. Select **2** and sign in with the correct details.
3. Try an incorrect password and confirm login is rejected.
4. Select **3** and reset the password using the recovery PIN.
5. Sign in with the new password.
6. Select **4** to exit.

The first run creates `users.json` automatically. That file contains salted
hashes, not plain-text passwords or PINs.

## Learning goals
- Functions and conditional statements
- Loops and user input
- Dictionaries and JSON file handling
- Exception handling
- Password hashing with Python's `hashlib`
- Secure hash comparison with `hmac`

## Security note
This is an educational local project, not a production authentication service.
It does not include rate limiting, account lockout, encrypted database storage,
or secure handling of terminal input. Do not reuse real passwords or PINs.
