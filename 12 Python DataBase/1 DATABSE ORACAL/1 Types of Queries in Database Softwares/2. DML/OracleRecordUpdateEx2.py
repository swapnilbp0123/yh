#program for Updating Emp Sal and Comp Name based Emp Number
#OracleRecordUpdateEx2.py
import oracledb as orc
def recordupdate():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Read emp number for Updating sal and comp name
        empno = int(input("Enter Employee Number for Updating other Details: "))
        newempsal = float(input("Enter Employee New Salary: "))
        newcompname = input("Enter Employee New Comp Name: ")
        #Step-4
        iq="update employee set sal=%f,cname='%s' where eno=%d"
        curobj.execute(iq %(newempsal,newcompname,empno))     #Step-4
        conobj.commit()
        if(curobj.rowcount>0):
            print("{} Employee Record Updated".format(curobj.rowcount))
        else:
            print("Employee Number Does not Exist")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
recordupdate()