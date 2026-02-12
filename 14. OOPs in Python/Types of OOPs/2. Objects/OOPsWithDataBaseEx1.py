#Program for accepoting employee Values from KBD
# and Place them as Record in Employee Table in MySQL
#OOPsWithDataBaseEx1.py
import mysql.connector
class Employee:
    def acceptempvalues(self):
        self.empno=int(input("Enter the employee number: "))
        self.name=input("Enter the employee name: ")
        self.sal=float(input("Enter the employee salary: "))
        self.cname=input("Enter the employee Comp name: ")
    def saveempvalues(self):
        self.acceptempvalues()
        #write PDBC Code with MySQL
        try:
            conobj=mysql.connector.connect(host="localhost",
                                           user="root",
                                           passwd="root",
                                           use_pure=True,
                                           database="batch4pm")
            curobj=conobj.cursor()
            iq="insert into employee values (%d,'%s',%f,'%s')" % (self.empno,self.name,self.sal,self.cname)
            curobj.execute(iq)
            conobj.commit()
            print("{} Employee Record Saved Successfully".format(curobj.rowcount))
        except mysql.connector.DatabaseError as db:
            print("Problem in MySQL:",db)

#Main Program
eo=Employee()
eo.saveempvalues()