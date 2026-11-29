# Pharmacy Stock and Expiry Manager

A Python-based pharmacy management application designed to manage medicine inventory, track expiry dates, and maintain user accounts using an SQLite database.

## Features

- User Registration and Login
- Password Hashing using SHA-256
- Add New Medicines
- View All Medicine Records
- Update Medicine Details
- Delete Medicine Records
- Track Medicine Quantity and Price
- Store Medicine Expiry Dates
- Input Validation
- Empty Records Message
- SQLite Database Integration

## Technologies Used

- Python
- SQLite3
- SQL
- hashlib
- datetime

## CRUD Operations

| Operation | Description |
|---|---|
| Create | Add new medicine records |
| Read | View all medicine records |
| Update | Modify existing medicine details |
| Delete | Remove medicine records |

## Project Structure

```text
Pharmacy-Stock-and-Expiry-Manager/
│
├── main.py
├── database.py
├── pharmacy.db
├── .gitignore
└── README.md
```

## Database Structure

The application uses SQLite with three tables:

- **users** – Stores user account information.
- **medicines** – Stores medicine details, price, quantity, and expiry date.
- **sales** – Stores sales-related records.

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/0nkar404/student-management-system
   ```

2. Navigate to the project directory:

   ```bash
   cd pharmacy-stock-expiry-manager
   ```

3. Run the application:

   ```bash
   python main.py
   ```

4. Register an account and log in to access the medicine management menu.

## Security

User passwords are hashed using SHA-256 before being stored in the database.

**Note:** SHA-256 is used for demonstration purposes. Production applications should use a dedicated password-hashing algorithm such as **Argon2id or bcrypt**.

## Future Improvements

- Automatic medicine expiry alerts.
- Low-stock notifications.
- Medicine sales management.
- Generate inventory reports.
