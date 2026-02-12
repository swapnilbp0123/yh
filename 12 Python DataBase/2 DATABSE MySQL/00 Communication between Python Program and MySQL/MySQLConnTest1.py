#Program for Getting the connection from MySQL
#MySQLConnTest1.py
import mysql.connector as mc
conobj=mc.connect(host='localhost',
                  user='root',
                  password='root',
                  use_pure=True)
print("Python Program got connection from mySQL")