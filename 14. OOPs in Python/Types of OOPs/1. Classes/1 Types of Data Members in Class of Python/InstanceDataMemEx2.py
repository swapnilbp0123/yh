#program for Storing Student Number,Name and Marks by using Classes and Objects
#InstanceDataMemEx2.py
class Student:pass

#main program
#create 2 objects of student Class
print("----------------------------------------------------")
s1=Student()
s2=Student()
print("Initial Content of s1 Object=",s1.__dict__)
print("Initial Content of s2 Object=",s2.__dict__)
print("Number of Values of s1 Object=",len(s1.__dict__))
print("Number of Values of s2 Object=",len(s2.__dict__))
print("----------------------------------------------------")
#Place Data Members in s1--Instance Data Members--through an object
s1.sno=100
s1.name="Rossum"
s1.marks=34.56
#Place Data Members in s2--Instance Data Members--through an object
s2.sno=200
s2.name="Travis"
s2.marks=64.56
s2.colname="JNTU"
#Display the Instance Data Members of s1 Object
print("Initial Content of s1 Object=",s1.__dict__)
print("Number of Values of s1 Object=",len(s1.__dict__))
print("----------------------------------------------------")
#Display the Instance Data Members of s1 Object
print("Initial Content of s2 Object=",s2.__dict__)
print("Number of Values of s2 Object=",len(s2.__dict__))
print("---------------------OR-------------------------------")
print("First Student Data")
for idm,idv in s1.__dict__.items():
    print("\t{}--->{}".format(idm,idv))
print("----------------------------------------------------")
print("Second Student Data")
for idm in s2.__dict__.keys():
    print("\t{}--->{}".format(idm,s2.__dict__.get(idm)))
print("----------------------------------------------------")