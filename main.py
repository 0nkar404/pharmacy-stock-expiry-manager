# from database import get_connection

# conn = get_connection()
# print("Database connected!")
# conn.close()

# from database import create_tables

# create_tables()
# print("Tables created!")

import hashlib
import sqlite3
from datetime import datetime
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
        current_user = User(username)
        current_user.greet()
        return True
    else:
        print("Wrong username or password.")
        return False

class Medicine:
    def __init__(self, id, name, price, quantity, expiry_date):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.expiry_date = expiry_date

    def is_expired(self):
        expiry = datetime.strptime(self.expiry_date, "%Y-%m-%d")
        return expiry < datetime.now()

    def __str__(self):
        status = " (EXPIRED)" if self.is_expired() else ""
        return f"{self.id}  | {self.name} | {self.price} | {self.quantity} | {self.expiry_date}{status}"

class User:
    def __init__(self, username):
        self.username = username

    def greet(self):
        hour = datetime.now().hour

        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"

        print(f"{greeting}, {self.username}!")

class MedicineManager:
    def get_all(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, name, price, quantity, expiry_date FROM medicines")
        rows = cur.fetchall()
        conn.close()
        return [Medicine(*row) for row in rows]


    def add(self, name, price, quantity, expiry):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO medicines (name, price, quantity, expiry_date) VALUES (?, ?, ?, ?)",
            (name, price, quantity, expiry)
        )
        conn.commit()
        conn.close()

manager = MedicineManager()

#ADD Medicine Function 
def add_medicine():
    name = input("Medicine name: ")

    try:
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Price and quantity must be numbers.")
        return

    expiry = input("Expiry date (YYYY-MM-DD): ")
    try:
        datetime.strptime(expiry, "%Y-%m-%d")
    except ValueError:
        print("Wrong date format. Use YYYY-MM-DD, like 2027-05-30.")
        return

    manager.add(name, price, quantity, expiry)
    print("Medicine added!")

#View Medicines :

def view_medicines():
    medicines = manager.get_all()

    if not medicines:
        print("No medicines found.")
        return

    print("\nID | Name | Price | Qty | Expiry")

    for medicine in medicines:
        print(medicine)

def update_medicine():
    try:
        medicine_id = int(input("Enter medicine ID to update: "))
    except ValueError:
        print("Medicine ID must be a number.")
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, price, quantity, expiry_date FROM medicines WHERE id = ?",
                (medicine_id,))
    medicine = cur.fetchone()

    if not medicine:
        print(f"No medicine found with ID {medicine_id}.")
        conn.close()
        return

    print(f"Current record: {medicine}")
    name = input("Enter new medicine name: ")

    try:
        price = float(input("Enter new price: "))
        quantity = int(input("Enter new quantity: "))
        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative.")
            conn.close()
            return
    except ValueError:
        print("Price must be a number and quantity must be a whole number.")
        conn.close()
        return

    expiry = input("Enter new expiry date (YYYY-MM-DD): ")
    try:
        datetime.strptime(expiry, "%Y-%m-%d")
    except ValueError:
        print("Wrong date format. Use YYYY-MM-DD.")
        conn.close()
        return

    cur.execute(
        "UPDATE medicines SET name = ?, price = ?, quantity = ?, expiry_date = ? "
        "WHERE id = ?",
        (name, price, quantity, expiry, medicine_id)
    )
    conn.commit()
    conn.close()
    print("Medicine updated successfully!")

# Medicine menu chart

def medicine_menu():
    while True:
        print("\n--- Medicine Menu ---")
        print("1. Add Medicine")
        print("2. View Medicines")
        print("3. Update Medicine")
        print("4. Logout")
        choice = input("Enter choice: ")

        if choice == "1":
            add_medicine()
        elif choice == "2":
            view_medicines()
        elif choice == "3":
            update_medicine()
        elif choice == "4":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

# Menu Chart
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
                medicine_menu()
        elif choice == "3":
            break
        else:
            print("Invalid choice !")

main()