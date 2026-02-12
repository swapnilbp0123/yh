#programk for Obtaining the connection from Oracle DB
#OracleConnTest2.py
import oracledb as orc #Step-1
try:
    conobj=orc.connect("system/tiger@127.0.0.1/orcl") #Step-2
    print("Python Program Got connection from Oracle DB")
    print("Type of conobj=",type(conobj))
except orc.DatabaseError as db:
    print("Problem in Oracle DB:",db)