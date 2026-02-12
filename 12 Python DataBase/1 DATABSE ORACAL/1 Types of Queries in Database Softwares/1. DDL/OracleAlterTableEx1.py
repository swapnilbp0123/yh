#Program for altering the Column Sizes of Employee Table in Oracle
#OracleAlterTableEx1.py
import oracledb as orc
def tablealter():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        aq="alter table employee modify(eno number(3),name varchar2(15))"
        curobj.execute(aq)#Step-4
        print("Table altered  successfully-verify") #Step-5
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
tablealter()