#program for Creating Cursor Object
#MySQLCursorTest1.py
import mysql.connector as mc
def getconandcursor():
    try:
        conobj=mc.connect(host='127.0.0.1',
                          user='root',
                          password='root',
                          use_pure=True)
        print("Python Program got connection from mySQL")
        curobj=conobj.cursor()
        print("Python Program Created Cursor Object")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB")

#main program
getconandcursor()