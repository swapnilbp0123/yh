#programk for Obtaining the connection from Oracle DB
#OracleConnTest1.py
import oracledb as orc
try:
    conobj=orc.connect("system/tiger@localhost/orcl")
    print("Python Program Got connection from Oracle DB")
    print("Type of conobj=",type(conobj))
except orc.DatabaseError as db:
    print("Problem in Oracle DB:",db)