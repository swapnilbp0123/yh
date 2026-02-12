#Program for Reading and Dispaying the Values of Objects of Student
# along with Common city and Course
#InstanceClassLevelMethodEx.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs = "PYTHON"  # OR Student.crs="PYTHON"
        cls.getcity()
    @classmethod
    def getcity(cls):
        cls.city = "HYD"  # OR Student.city="HYD"
    def readstudvals(self,objinfo):
        print("Enter {} Object information".format(objinfo))
        self.sno=int(input("\tEnter Student Number:"))
        self.name=input("\tEnter Student Name:")
        self.marks=float(input("\tEnter Student Marks:"))
        print("--------------------------------------------")
        self.dispstudvals(objinfo) # insatance Method Calling another instance method
    def dispstudvals(self,objinfo):
        Student.getcrs() #Calling Class Level Method from instance Method
        print("--------------------------------------------")
        print("{} Object Information:".format(objinfo))
        print("\tStudent Number:{}".format(self.sno))
        print("\tStudent Name:{}".format(self.name))
        print("\tStudent Marks:{}".format(self.marks))
        print("\tSTUDENT COURSE=",Student.crs)
        print("\tSTUDENT CITY=",Student.city)
        print("--------------------------------------------")

#main program
#Create two Objects
s1=Student()
s2=Student()
#read the values the Values for s1 Object
s1.readstudvals("First")
#read the values the Values for s2 Object
s2.readstudvals("Second")
