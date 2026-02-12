#EmployeeAdd.py<----Module Name
import pickle
def isunique(eno):
    with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\Project source code Employee informtion  System\\empproject.data", "rb") as fp:
        records = list()  # Outer Record for storing emp records
        while (True):
            try:
                record = pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #Check for Unique
    found=True
    for record in records:
        if (record[0]==eno):
            found=False
            break
    return found

def addemployee():
    with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\Project source code Employee informtion  System\\empproject.data","ab") as fp:
        try:
            print("-" * 40)
            eno = int(input("Enter Employee Number:"))
            # place the employee values in list object
            if(isunique(eno)):
                ename = input("Enter Employee Name:")
                sal = float(input("Enter Employee Salary:"))
                lst = list()
                lst.append(eno)
                lst.append(ename)
                lst.append(sal)
                print("-" * 40)
                # save the employee object into file by using dump()
                pickle.dump(lst, fp)
                print("\tEmployee Data Saved Successfully in File")
            else:
                print("\tEmployee Number Already Exists in File-try with new emp number")
        except ValueError:
            print("\tDon't enter alnums,strs and symbols for sno,empsal")