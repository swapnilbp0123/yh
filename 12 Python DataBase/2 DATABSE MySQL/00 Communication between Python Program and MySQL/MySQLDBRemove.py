#program for Droping the Database name
#MySQLDBRemove.py
import mysql.connector as mc
def dropdb():
    try:
        conobj=mc.connect(host='127.0.0.1',
                          user='root',
                          password='root',
                          use_pure=True)
        curobj=conobj.cursor()
        #Create database
        dbq="drop database kvr"
        curobj.execute(dbq)
        print("DataBase Droped from MySQL--verify")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB",db)
#main program
dropdb()