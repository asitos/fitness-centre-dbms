import mysql.connector as sql

asitos = sql.connect(host='localhost', user='root', passwd='rootmysql', database='asitos_Fitness')
if asitos.is_connected():
    print("Connected to Database.")

while True:
    print('')
    print('')
    print("WELCOME TO ASITOS FITNESS CENTRE")
    print('')
    print('')
    print("TO LOGIN PRESS                         :1")
    print('')
    print('')
    print("TO CREATE YOUR NEW ACCOUNT PRESS       :2")
    print('')
    print('')
    print("TO DELETE YOUR ACCOUNT PRESS           :3")
    print('')
    print('')
    print("TO EXIT PRESS                          :4")
    print('')

    c = int(input("Enter your choice: "))
    if (c==1):
        print('')
        print("To login, please enter your User ID and password: ")
        print('')
        userID = input("Enter your User ID(U0XX): ")
        print('')
        passwd = input("Enter your Password: ")
        print('')
        name = input("Enter your name: ")
        print('')
        c1 = asitos.cursor()
        c1.execute("SELECT * FROM asitos_fitness_users")
        data = c1.fetchall()
        count = c1.rowcount
            
        for row in data:
            if (userID in row) and (passwd in row):
                print('')
                print("SUCCESSFULLY LOGGED IN.")
                while True:   
                    print((name)+", Welcome to asitos fitness centre!")
                    print('')
                    print('')
                    print("TO SEE CUSTOMER DETAILS PRESS                  :1")
                    print('')
                    print("TO UPDATE CUSTOMER DETAILS PRESS               :2")
                    print('')
                    print("TO SEE ITEMS IN GYM PRESS                      :3")
                    print('')
                    print("TO UPDATE NEW ITEMS PRESS                      :4")
                    print('')
                    print("TO EXIT PRESS                                  :5")
                    print('')
                    c2 = int(input("Enter your choice: "))
                    if (c2==1):
                        c1 = asitos.cursor()
                        c1.execute("SELECT * FROM Customer")
                        data = c1.fetchall()
                        count = c1.rowcount
                        print("Total customers are", count)
                        for row in data:
                            print(row)
                                
                    elif (c2==2):
                        print('')
                        print("To update customer details, enter the following details: ")
                        print('')
                        customerID = input("Enter customer ID (C0XX): ")
                        print('')
                        customerName = input("Customer name: ")
                        print('')
                        customerAddress = input("Enter customer's address: ")
                        print('')
                        joinDate = input("Enter customer's join date (YYYY-MM-DD): ")
                        print('')
                        amtPaid = int(input("Paid amount: "))
                        print('')
                        c1 = asitos.cursor()
                        # c1.execute("CREATE TABLE Customer (Customer_ID varchar(4) PRIMARY KEY, Customer_Name varchar(100), Customer_Address varchar(100), Join_Date varchar(20), Amt_Paid int(10))")
                        updateDetails1 = "INSERT INTO Customer VALUES('"+ (customerID) +"','"+ (customerName) +"','"+ (customerAddress) +"','"+ (joinDate) +"','" + str(amtPaid) +"')"
                        c1.execute(updateDetails1)
                        asitos.commit()
                        print("Customer details successfully updated.")
                            
                    elif (c2==3):
                        print("FOLLOWING ITEMS ARE THERE IN "+ (name)+"'S GYM." )
                        c1 = asitos.cursor()
                        c1.execute("SELECT * FROM gym_items")
                        data = c1.fetchall()
                        count = c1.rowcount
                        print("Total gym items are", count)
                        for row in data:
                            print(row)
                                
                    elif (c2==4):
                        print("To update new items, enter the following details: ")
                        objectID = input("Enter object code(OBXX): ")
                        objectName = input("Enter the name of gym item: ")
                        purchaseDate = input("Enter the date of purchase(YYYY-MM-DD): ")
                        repairDate = input("Enter the date of repair: ")
                        totalPeople = int(input("Total people using the item: "))
                            
                        updateDetails2 = "INSERT INTO gym_items VALUES('"+ (objectID) +"','"+ (objectName) +"','"+ (purchaseDate) +"','"+ (repairDate) +"','"+ str(totalPeople) +"')"
                        c1.execute(updateDetails2)
                        asitos.commit()
                        print("Items are successfully updated.")

                    elif (c2==5):
                        print("Logging out, going back to main menu.")
                        break
                            
                    else:
                        print("Invalid choice, going back to main menu.")
                        break
            else:
                print("Invalid credentials, going back to main menu.")
                break
                
            
    elif (c==2):
        print('')
        print("To create your account, please enter your UserID and password:")
        print('')
        c1 = asitos.cursor()
        # c1.execute("CREATE TABLE asitos_fitness_users (UserID varchar(4) PRIMARY KEY, Password varchar (100), Name varchar(100))")
        userID = (input("Choose your UserID(U0XX): "))
        print('')
        passwd = input("Enter your Password: ")
        print('')
        name = input("Enter your name: ")
        print('')
        c1 = asitos.cursor()
        update="INSERT INTO asitos_fitness_users VALUES ('"+ (userID) + "','" + (passwd) + "','" + (name) +"')"
        c1.execute(update)
        asitos.commit()
        print("Account Created")

    elif (c==3):
        print('')
        print("To delete your account, confirm your UserID: ")
        print('')
        c1 = asitos.cursor()
        userID = input("Enter your User ID(U0XX): ")
        deletion = "DELETE FROM asitos_fitness_users WHERE UserID = '"+ (userID) + "'"
        c1.execute(deletion)
        asitos.commit()
        print("Account Deleted.")
        
    elif (c==4):
        print("Visit Again.")
        print('')
        print("Thank you! <3333")
        break

    else:
        print("Invalid choice, restarting program.")

    


    
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
