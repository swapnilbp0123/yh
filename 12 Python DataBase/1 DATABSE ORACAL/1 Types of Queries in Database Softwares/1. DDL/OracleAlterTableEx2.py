#Program for altering the Employee Table in Oracle by adding new Col name
#OracleAlterTableEx2.py
import oracledb as orc #Step-1
def tablealter():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        aq="alter table employee add(cname varchar2(10) not null)"
        curobj.execute(aq)#Step-4
        print("Table altered  successfully-verify") #Step-5
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
tablealter()