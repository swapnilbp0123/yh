#program for Updating Emp Sal and Comp Name based Emp Number
#OracleRecordUpdateEx1.py
import oracledb as orc
def recordupdate():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        iq="update employee set sal=11.25,cname='IBM' where eno=100"
        curobj.execute(iq)#Step-4
        conobj.commit()
        print("Employee Record Updated")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
recordupdate()