#program for Creating Data Base in MySQL
#MySQLDBCreate.py
import mysql.connector as mc
def createdb():
    try:
        conobj=mc.connect(host='127.0.0.1',
                          user='root',
                          password='root',
                          use_pure=True)
        curobj=conobj.cursor()
        #Create database
        dbq="create database kvr"
        curobj.execute(dbq)
        print("DataBase Created in MySQL--verify")
    except mc.DatabaseError as db:
        print("Problem in MySQL DB",db)
#main program
createdb()