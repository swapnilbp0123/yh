#Program for Droping the table from Oracle Database
#OracleDropTableEx.py
import oracledb as orc #step-1
def tabledrop():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        dt="drop table teacher"
        curobj.execute(dt)#Step-4
        print("Table Dropped successfully-verify") #Step-5
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
tabledrop()