#Program for Creating Table in Oracle DB
#OracleTableCreate.py
import oracledb as orc #Step-1
def tablecreate():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        tq="create table teacher(tno number(2) primary key,name varchar2(10) not null, sal number(5,2) not null)"
        curobj.execute(tq)#Step-4
        print("Table created successfully-verify")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main program
tablecreate()