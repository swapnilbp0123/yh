#program for Deleting the record based on Emp Number
#OracleDeleteEx1.py
import oracledb as orc
def recorddelete():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        dq="delete from employee where eno=400"
        curobj.execute(dq)#Step-4
        conobj.commit()
        if (curobj.rowcount > 0):
            print("{} Employee Record Deleted".format(curobj.rowcount))
        else:
            print("Employee Number Does not Exist")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
recorddelete()