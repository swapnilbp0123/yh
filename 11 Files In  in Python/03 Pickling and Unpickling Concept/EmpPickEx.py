#program for Reading the Employee Values from Key Board and save them in file
#By using Pickling Process
#EmpPickEx.py
import pickle
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\03 Pickling and Unpickling Concept\\emp.pick","ab") as fp:
  
    while(True):
        try:
            #accept the emp values from Key board
            print("-"*40)
            eno=int(input("Enter Employee Number:"))
            ename=input("Enter Employee Name:")
            sal=float(input("Enter Employee Salary:"))
            print("-" * 40)
            #place the employee values in list object
            lst=list()
            lst.append(eno)
            lst.append(ename)
            lst.append(sal)
            #save the employee object into file by using dump()
            pickle.dump(lst,fp)
            print("\tEmployee Data Saved Successfully in File")
            ch=input("Do u wanna insert another Employee Record(yes/no):")
            if(ch.lower()=="no"):
                print("Thx for using program")
                break
        except ValueError:
            print("Don't Enter alnums,strs and symbols for eno and sal")

