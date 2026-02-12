#Program for demonstrating the ClassLevel Method
#ClassMethodEx.py
class Teacher:
    def getteacherdata(self):
        self.tno=int(input("Enter Teacher Number:"))
        self.tname=input("Enter Teacher Name:")
        self.subject=input("Enter Teacher Subject:")
    
class Student:
    def getstudentdata(self):
        self.sno=int(input("Enter Student Number:"))
        self.sname=input("Enter Student Name:")

class Employee:
    def getemployeedata(self):
        self.eno=int(input("Enter Employee Number:"))
        self.ename=input("Enter Employee name:")
        self.sal=float(input("Enter Employee Salary:"))

class HYD:
    @classmethod
    def  dispobjdata(cls,objdata,objinfo):
        print("{} Object Information".format(objinfo))
        for k,v in objdata.__dict__.items():
            print("\t{}--->{}".format(k,v))
        print("-------------------------------------------------")

#Main Program
t1=Teacher()
t1.getteacherdata()
print("---------------------------------------------------------")
s1=Student()
s1.getstudentdata()
print("---------------------------------------------------------")
e1=Employee()
e1.getemployeedata()
#display t1 , s1 and e1 Data with single method
#In general i want to display the content any object of any class
HYD.dispobjdata(t1,"Teacher")
HYD.dispobjdata(s1,"Student")
HYD.dispobjdata(e1,"Employee")