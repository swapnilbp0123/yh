#Program for Creating Cursor Object
#OracleCursorObjEx.py
import oracledb as orc #Step-1
try:
    conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
    print("-------------------------------------------------")
    print("Python Program Got connection from Oracle DB")
    print("Type of conobj=",type(conobj))
    print("-------------------------------------------------")
    curobj=conobj.cursor() #Step-3
    print("Python Program Created an object of cursor")
    print("Type of curobj=",type(curobj))
except orc.DatabaseError as db:
    print("Problem in Oracle DB:", db)