# IRCTC-Ticket-Booking-System
A console-based train ticket booking application built with Python and MySQL. It simulates the core features of the IRCTC platform: account creation, login, ticket booking, and ticket management.

## Features

- Create an account and log in
- Purchase a ticket
- Check ticket status using a PNR number
- Cancel a ticket and request a refund
- View or delete account details

## Requirements

- Python 3.x
- A running MySQL server
- `mysql-connector-python`

Install the package with:

```
pip install mysql-connector-python
```

## Usage

1. Make sure your MySQL server is running and you have login credentials for it.
2. Run the script:

```
python code.py
```

3. Enter your MySQL hostname, username, and password when prompted.
4. On first run, the script creates an `IRCTC` database with `accounts` and `tickets` tables.
5. Use the on-screen menu to create an account, log in, and manage tickets.

## Database Schema

**accounts**: id, pass, name, sex, age, dob, ph_no

**tickets**: id, PNR, train, doj, tfr, tto

## Notes

- This is a learning project. Passwords are stored in plain text and SQL queries use basic string formatting, so it should not be used in production.
- The database is created fresh each run. If `IRCTC` already exists, drop it first or the script will raise an error.
