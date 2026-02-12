#Program for Demonstrating How Gabage Collector Calls Its Destructor.
#DestEx1.py
import time
class Employee:
    def __init__(self,eno,ename):
        print('I am from Constructor Initlized Current Object:',id(self))
        self.eno=eno
        self.ename=ename
        print('\tEmp Number:{}'.format(self.eno))
        print('\tEmp Name:{}'.format(self.ename))
        print("-----------------------------------------------------")
    def __del__(self):
        print("GC calls  __del__()  for De-Allocating the Memory of Current Object:{}".format(id(self)))

#Main Program
print("Program Execution Started")
e1=Employee(10,"Rossum") # Object Creation --Makes the PVM to Call Constructor
e2=Employee(20,"Travis") # Object Creation --Makes the PVM to Call Constructor
e3=Employee(30,"Kinney") # Object Creation --Makes the PVM to Call Constructor
print("Program Execution Ended")
time.sleep(5)
#Here GC calls Its Own destructor--Called Automatic Garbage Collection