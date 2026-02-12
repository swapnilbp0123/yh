#program for Deleting the record based on Emp Number
#OracleRecordDeleteEx2.py
import oracledb as orc
def recorddelete():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        empno = int(input("Enter Employee Number for Deleting the record: "))
        #Step-4
        dq="delete from employee where eno=%d" %empno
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