#EmployeeSearch.py<---Module Name
import pickle
def searchemployee():
    with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\Project source code Employee informtion  System\\empproject.data","rb") as fp:
        records=list() #Outer Record for storing emp records
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #display the file records
    empno=int(input("Enter Employee No to Search:"))
    found=False
    for record in records:
        if(record[0]==empno):
            found=True
            break
    print("-" * 50)
    if(found):
        print("\tEmployee Found-Valid Employee")
    else:
        print("\tEmployee Does not Exist--Invalid Employee")
    print("-" * 50)
