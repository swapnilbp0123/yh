#Program for Reading and Dispaying the Values of Objects of Student
#InstanceMethodEx3.py
class Student:
    def readstudvals(self,objinfo):
        print("Enter {} Object information".format(objinfo))
        self.sno=int(input("\tEnter Student Number:"))
        self.name=input("\tEnter Student Name:")
        self.marks=float(input("\tEnter Student Marks:"))
        print("--------------------------------------------")
        self.dispstudvals(objinfo) # insatance Method Calling another instance method
    def dispstudvals(self,objinfo):
        print("--------------------------------------------")
        print("{} Object Information:".format(objinfo))
        print("\tStudent Number:{}".format(self.sno))
        print("\tStudent Name:{}".format(self.name))
        print("\tStudent Marks:{}".format(self.marks))
        print("--------------------------------------------")

#main program
#Create two Objects
s1=Student()
s2=Student()
#read the values the Values for s1 Object
s1.readstudvals("First")
#read the values the Values for s2 Object
s2.readstudvals("Second")
