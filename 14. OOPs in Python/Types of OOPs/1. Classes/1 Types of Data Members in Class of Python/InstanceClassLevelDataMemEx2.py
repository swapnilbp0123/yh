#program for Storing Student Number,Name , Marks and Course for Students by using Classes and Objects
#InstanceClassLevelDataMemEx.py
class Student:
    crs="PYTHON"
    city="HYD"  # Here crs and city are Called Class Level Data members

#main program
#create 2 objects of student Class
print("--------------------------------------")
s1=Student()
s2=Student()
print("Id of s1 Object=",id(s1))
print("Id of s2 Object=",id(s2))
print("--------------------------------------")
#Place Data Members in s1--Instance Data Members--through an object
s1.sno=int(input("Enter First Student Number:"))
s1.name=input("Enter First Student Name:")
s1.marks=float(input("Enter First Student Marks:"))
print("--------------------------------------")
#Place Data Members in s2--Instance Data Members--through an object
s2.sno=int(input("Enter Second Student Number:"))
s2.name=input("Enter Second Student Name:")
s2.marks=float(input("Enter Second Student Marks:"))
print("--------------------------------------")
#Display the Instance Data Members of s1 Object
print("First Student Data")
print("\tStudent Number:{}".format(s1.sno))
print("\tStudent Name:{}".format(s1.name))
print("\tStudent Marks:{}".format(s1.marks))
print("\tSTUDENT COURSE=",Student.crs)
print("\tSTUDENT CITY=",Student.city)
print("--------------------------------------")
#Display the Instance Data Members of s2 Object
print("Second Student Data")
print("\tStudent Number:{}".format(s2.sno))
print("\tStudent Name:{}".format(s2.name))
print("\tStudent Marks:{}".format(s2.marks))
print("\tSTUDENT COURSE=",Student.crs)
print("\tSTUDENT CITY=",Student.city)
print("--------------------------------------")