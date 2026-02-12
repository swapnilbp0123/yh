#EmployeePick.py<---Module Name
import pickle
from Employee import Employee
class EmployeePick:
    def saveempdata(self):
        with open("empdata.pick", "ab") as fp:
            while(True):
                #accept the employee values
                print("-"*50)
                empno=int(input("Enter employee no: "))
                empname=input("Enter employee name: ")
                empsal=float(input("Enter employee salary: "))
                print("-" * 50)
                eo=Employee()
                eo.setEmpValues(empno,empname,empsal)
                #save employee object data into file
                pickle.dump(eo, fp)
                print("Employee data saved ina file")
                print("-" * 50)
                ch=input("Do you wish to continue insert(yes/no): ")
                if(ch.lower()=="no"):
                    print("Thank you for using Program")
                    break

#Main Program
ep=EmployeePick()
ep.saveempdata()
