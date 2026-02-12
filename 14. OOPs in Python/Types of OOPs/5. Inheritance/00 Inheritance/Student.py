#Student.py<---Module Name
from College import College as C
class Student(C):
    def getstudentdet(self):
        self.sno=int(input("Enter Student Number:"))
        self.sname=input("Enter Student Name:")
        self.crs=input("Enter Student Course:")
        self.getcollegedet()
        self.getunivdet()
    def dispstudentdet(self):
        self.dispunivdet()
        self.dispcollegedet()
        print("-"*50)
        print("\tStudent Number:",self.sno)
        print("\tStudent Name:",self.sname)
        print("\tStudent Course:",self.crs)
        print("-"*50)