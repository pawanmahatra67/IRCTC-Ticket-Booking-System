import mysql.connector as sql
from random import randint

print("Enter the details of your MySQL Server:")
x = input("Hostname: ")
y = input("User: ")
z = input("Password: ")
con = sql.connect(host=x,
                  user=y,
                  password=z)
con.autocommit = True
cur = con.cursor()

cur.execute("CREATE DATABASE IRCTC;")
cur.execute("USE IRCTC;")
s = "CREATE TABLE accounts" \
    "(id   int primary key," \
    "pass  varchar(16)," \
    "name  varchar(100)," \
    "sex   char(1)," \
    "age   varchar(3)," \
    "dob   date," \
    "ph_no char(10));"
cur.execute(s)
s = "CREATE TABLE tickets" \
    "(id    int," \
    "PNR    int," \
    "train  varchar(25)," \
    "doj    date," \
    "tfr    varchar(100)," \
    "tto    varchar(100));"
cur.execute(s)


def login_menu():
    print("WELCOME TO THE IRCTC PORTAL")
    print("1. Create New Account \n"
          "2. Log In \n"
          "3. Exit")
    opt = int(input("Enter your choice: "))
    if opt == 1:
        create_acc()
    elif opt == 2:
        login()
    else:
        e = input("Exit the portal? (Y/N) ")
        if e in "Nn":
            login_menu()


def create_acc():
    print("Enter the details to create your account:")
    i = randint(1000, 10000)
    print(f"Your generated ID is: {i}")
    p = input("Enter your password: ")
    n = input("Enter your name: ")
    sex = input("Enter your gender (M/F/O): ")
    age = input("Enter your age: ")
    dob = input("Enter your date of birth (YYYY-MM-DD): ")
    ph = input("Enter your contact number: ")
    s1 = "INSERT INTO accounts VALUES" \
         f"({i}, '{p}', '{n}', '{sex.upper()}', " \
         f"{age}, '{dob}', '{ph}');"
    cur.execute(s1)
    print("Now you may log in with your newly created account!")
    login()


def login():
    global a
    try:
        a = int(input("Enter your ID: "))
        b = input("Enter your password: ")
        s2 = f"SELECT name FROM accounts " \
             f"WHERE id = {a} AND pass = '{b}';"
        cur.execute(s2)
        j = cur.fetchone()
        print(f"Welcome back {j[0]}!")
        main_menu()
    except:
        print("Your account was not found!")
        print("You can: \n"
              "1. Try logging in again \n"
              "2. Create a new account")
        ch = input("Enter your choice: ")
        if ch == "1":
            login()
        elif ch == "2":
            create_acc()
        else:
            print("Invalid choice!")
            x1 = input("Exit the portal? (Y/N) ")
            if x1 in "Nn":
                login_menu()
