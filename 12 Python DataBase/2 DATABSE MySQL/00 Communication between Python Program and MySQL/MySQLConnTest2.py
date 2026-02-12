#Program for Getting the connection from MySQL
#MySQLConnTest1.py
import mysql.connector as mc
def getcon():
    try:
        conobj=mc.connect(host='127.0.0.1',
                          user='root',
                          password='root',
                          use_pure=True)
        print("Python Program got connection from mySQL")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB")

#main program
getcon()