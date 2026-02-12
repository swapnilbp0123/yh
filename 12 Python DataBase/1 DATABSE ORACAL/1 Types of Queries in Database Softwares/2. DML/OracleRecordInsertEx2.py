#program for Reading the Details of Emp and Insert them as Record in employee table
#OracleRecordInsertEx1.py
import oracledb as orc
def recordinsert():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #accept employee Details from KBD
        print("----------------------------------------------")
        empno=int(input("Enter Employee Number: "))
        empname=input("Enter Employee Name: ")
        empsal=float(input("Enter Employee Salary: "))
        empcomp=input("Enter Employee Comp Name:")
        print("----------------------------------------------")
        #Step-4
        iq="insert into employee values(%d,'%s',%f,'%s')" % (empno,empname,empsal,empcomp)
        curobj.execute(iq)#Step-4
        conobj.commit()
        print("{} Employee Record Inserted".format(curobj.rowcount))
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
#main p[rogram
recordinsert()