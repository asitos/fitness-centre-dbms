# Fitness Centre DBMS

A command-line interface (CLI) based Database Management System for a hypothetical fitness centre. This application is built with Python and uses a MySQL database to handle all data operations. It allows gym staff to manage user accounts, customer records, and the inventory of gym equipment through a simple, interactive menu.

![image](./logo.png)

---

## Project Overview

This system provides a simple yet effective way to computerize the daily operations of a fitness centre. It replaces manual record-keeping with a persistent database, allowing for efficient management of clients and equipment. The application features a secure login system for staff and provides separate functionalities for managing different aspects of the gym's data.

## Features

-   **User Authentication:** Secure, password-protected login system for staff.
-   **Account Management:** Staff can create new user accounts and delete existing ones.
-   **Customer Record Management (CRUD):**
    -   **Create:** Add new customers to the database.
    -   **Read:** View a list of all registered customers.
    -   **Update:** Add new customer records (the script uses INSERT, which can be modified for UPDATE).
-   **Gym Inventory Management (CRUD):**
    -   **Create:** Add new equipment to the gym's inventory.
    -   **Read:** View a list of all gym items.
    -   **Update:** Add new item records.
-   **Interactive CLI:** A menu-driven interface guides the user through all available options.

---

## Technologies Used

-   **Backend:** Python
-   **Database:** MySQL
-   **Connector:** `mysql-connector-python` library to interface between the Python script and the MySQL database.

---

## Database Schema

The application relies on a MySQL database named `asitos_Fitness` with the following three tables:

1.  **`asitos_fitness_users`**: Stores login credentials for staff.
    - `UserID` (VARCHAR(4), PRIMARY KEY)
    - `Password` (VARCHAR(100))
    - `Name` (VARCHAR(100))

2.  **`Customer`**: Stores details for the gym's clients.
    - `Customer_ID` (VARCHAR(4), PRIMARY KEY)
    - `Customer_Name` (VARCHAR(100))
    - `Customer_Address` (VARCHAR(100))
    - `Join_Date` (VARCHAR(20))
    - `Amt_Paid` (INT(10))

3.  **`gym_items`**: Stores details for the gym's equipment inventory.
    - `objectID` (VARCHAR(4), PRIMARY KEY)
    - `objectName` (VARCHAR(100))
    - `purchaseDate` (VARCHAR(20))
    - `repairDate` (VARCHAR(20))
    - `People_Using` (VARCHAR(20))

---

## Setup and Installation

To run this project on your local machine, follow these steps:

1.  **Prerequisites:**
    -   Python 3 installed.
    -   MySQL Server installed and running.

2.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    ```
    *(Replace with your actual GitHub repository URL)*

3.  **Install Dependencies:**
    ```bash
    pip install mysql-connector-python
    ```

4.  **Database Setup:**
    -   Open your MySQL client (e.g., MySQL Command Line Client, MySQL Workbench).
    -   Create the database:
        ```sql
        CREATE DATABASE asitos_Fitness;
        ```
    -   Use the database:
        ```sql
        USE asitos_Fitness;
        ```
    -   Create the required tables by running the following SQL commands:
        ```sql
        CREATE TABLE asitos_fitness_users (
            UserID VARCHAR(4) PRIMARY KEY,
            Password VARCHAR(100),
            Name VARCHAR(100)
        );

        CREATE TABLE Customer (
            Customer_ID VARCHAR(4) PRIMARY KEY,
            Customer_Name VARCHAR(100),
            Customer_Address VARCHAR(100),
            Join_Date VARCHAR(20),
            Amt_Paid INT(10)
        );

        CREATE TABLE gym_items (
            objectID VARCHAR(4) PRIMARY KEY,
            objectName VARCHAR(100),
            purchaseDate VARCHAR(20),
            repairDate VARCHAR(20),
            People_Using VARCHAR(20)
        );
        ```

5.  **Configure Script:**
    -   Open the Python script file.
    -   Find the line `asitos = sql.connect(...)`.
    -   Update the `host`, `user`, `passwd`, and `database` parameters to match your MySQL server configuration.

---

## How to Use

1.  Navigate to the project directory in your terminal.
2.  Run the application:
    ```bash
    python source.py
    ```
3.  The main menu will appear. Enter a number to choose an option (e.g., `1` to Login, `2` to Create Account).
4.  Follow the on-screen prompts to interact with the system.

---

## Source Code

<details>
<summary>Click to view the Python source code</summary>

```python
import mysql.connector as sql

# Establish connection to the database
# IMPORTANT: Update these credentials to match your local MySQL setup
asitos = sql.connect(host='localhost', user='root', passwd='rootmysql', database='asitos_Fitness')

if asitos.is_connected():
    print("Connected to Database.")

while True:
    print('\n\n')
    print("WELCOME TO ASITOS FITNESS CENTRE")
    print('\n')
    print("TO LOGIN PRESS                         :1")
    print("TO CREATE YOUR NEW ACCOUNT PRESS       :2")
    print("TO DELETE YOUR ACCOUNT PRESS           :3")
    print("TO EXIT PRESS                          :4")
    print('')
    
    try:
        c = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if (c==1):
        print('\nTo login, please enter your User ID and password:')
        userID = input("Enter your User ID(U0XX): ")
        passwd = input("Enter your Password: ")
        name = input("Enter your name: ")
        
        c1 = asitos.cursor()
        query = "SELECT * FROM asitos_fitness_users WHERE UserID = %s AND Password = %s"
        c1.execute(query, (userID, passwd))
        data = c1.fetchone()
            
        if data:
            print("\nSUCCESSFULLY LOGGED IN.")
            while True:   
                print(f"\n{name}, Welcome to asitos fitness centre!")
                print("\nTO SEE CUSTOMER DETAILS PRESS           :1")
                print("TO UPDATE CUSTOMER DETAILS PRESS        :2")
                print("TO SEE ITEMS IN GYM PRESS               :3")
                print("TO UPDATE NEW ITEMS PRESS               :4")
                print("TO EXIT PRESS                           :5")
                print('')
                
                try:
                    c2 = int(input("Enter your choice: "))
                except ValueError:
                    print("Invalid choice. Please enter a number.")
                    continue

                if (c2==1):
                    c1 = asitos.cursor()
                    c1.execute("SELECT * FROM Customer")
                    data = c1.fetchall()
                    count = c1.rowcount
                    print(f"Total customers are {count}")
                    for row in data:
                        print(row)
                            
                elif (c2==2):
                    print("\nTo update customer details, enter the following details:")
                    customerID = input("Enter customer ID (C0XX): ")
                    customerName = input("Customer name: ")
                    customerAddress = input("Enter customer's address: ")
                    joinDate = input("Enter customer's join date (YYYY-MM-DD): ")
                    amtPaid = int(input("Paid amount: "))
                    
                    c1 = asitos.cursor()
                    updateDetails1 = "INSERT INTO Customer VALUES(%s, %s, %s, %s, %s)"
                    c1.execute(updateDetails1, (customerID, customerName, customerAddress, joinDate, amtPaid))
                    asitos.commit()
                    print("Customer details successfully updated.")
                        
                elif (c2==3):
                    print(f"\nFOLLOWING ITEMS ARE THERE IN {name}'S GYM." )
                    c1 = asitos.cursor()
                    c1.execute("SELECT * FROM gym_items")
                    data = c1.fetchall()
                    count = c1.rowcount
                    print(f"Total gym items are {count}")
                    for row in data:
                        print(row)
                            
                elif (c2==4):
                    print("\nTo update new items, enter the following details:")
                    objectID = input("Enter object code(OBXX): ")
                    objectName = input("Enter the name of gym item: ")
                    purchaseDate = input("Enter the date of purchase(YYYY-MM-DD): ")
                    repairDate = input("Enter the date of repair: ")
                    totalPeople = int(input("Total people using the item: "))
                        
                    updateDetails2 = "INSERT INTO gym_items VALUES(%s, %s, %s, %s, %s)"
                    c1.execute(updateDetails2, (objectID, objectName, purchaseDate, repairDate, totalPeople))
                    asitos.commit()
                    print("Items are successfully updated.")

                elif (c2==5):
                    print("Logging out, going back to main menu.")
                    break
                        
                else:
                    print("Invalid choice, returning to logged-in menu.")
        else:
            print("\nInvalid credentials, going back to main menu.")
            
    elif (c==2):
        print("\nTo create your account, please enter your UserID and password:")
        userID = input("Choose your UserID(U0XX): ")
        passwd = input("Enter your Password: ")
        name = input("Enter your name: ")
        
        c1 = asitos.cursor()
        update="INSERT INTO asitos_fitness_users VALUES (%s, %s, %s)"
        c1.execute(update, (userID, passwd, name))
        asitos.commit()
        print("Account Created")

    elif (c==3):
        print("\nTo delete your account, confirm your UserID:")
        userID = input("Enter your User ID(U0XX): ")
        
        c1 = asitos.cursor()
        deletion = "DELETE FROM asitos_fitness_users WHERE UserID = %s"
        c1.execute(deletion, (userID,))
        asitos.commit()
        if c1.rowcount > 0:
            print("Account Deleted.")
        else:
            print("User ID not found.")
    
    elif (c==4):
        print("Visit Again.")
        print("\nThank you! <3333")
        break
        
    else:
        print("Invalid choice, please try again.")
```
</details>
