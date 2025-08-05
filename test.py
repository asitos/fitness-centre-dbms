import mysql.connector as sql

asitos = sql.connect(host='localhost', user='root', passwd='rootmysql', database='asitos_Fitness')
if asitos.is_connected():
    print("Connected to Database.")
