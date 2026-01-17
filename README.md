# Secure Login System 🔐

A Python-based authentication system demonstrating secure
password storage using cryptographic hashing.

## Features
- User signup and login system
- SHA-256 password hashing
- Prevention of duplicate usernames
- No plaintext password storage

## Tech Stack
- Python
- hashlib
- File handling

## How It Works
Passwords are hashed using SHA-256 and stored securely.
During login, entered passwords are hashed and compared
with stored hashes.

## How to Run
```bash
python auth.py
