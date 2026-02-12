#EmployeeUnPick.py<----Module Name
print("-"*50)
import pickle
class EmployeeUnPick:
    def readrecords(self):
        try:
            with open("empdata.pick", "rb") as fp:
                while(True):
                    try:
                        record = pickle.load(fp)
                        record.getEmpValues()
                    except EOFError:
                        break
        except FileNotFoundError:
            print("File Does Not Exist  ")

#Main Program
epo=EmployeeUnPick()
epo.readrecords()