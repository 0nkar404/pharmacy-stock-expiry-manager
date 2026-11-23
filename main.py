# from database import get_connection

# conn = get_connection()
# print("Database connected!")
# conn.close()

# from database import create_tables

# create_tables()
# print("Tables created!")

import hashlib
import sqlite3
from database import get_connection, create_tables

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def sign_up():
    username = input("Choose a username: ")
    password = input("Choose a password: ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hash_password(password))
        )
        conn.commit()
        print("Sign up successful! Now log in.")
    except sqlite3.IntegrityError:
        print("Username already taken.")
    conn.close()

def login():
    username = input("Username: ")
    password = input("Password: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, hash_password(password))
    )
    user = cur.fetchone()
    conn.close()

    if user:
        print("Login successful! Welcome,", username)
        return True
    else:
        print("Wrong username or password.")
        return False

def main():
    create_tables()
    while True:
        print("\n1. Sign Up")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            sign_up()
        elif choice == "2":
            if login():
                print("(| Medicine menu will come in the next step |)")
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

main()