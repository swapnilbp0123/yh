#Program for Demonstrating How Gabage Collector Calls Its Destructor.
#DestEx6.py
import time,sys
class Employee:
    def __init__(self,eno,ename):
        print('I am from Constructor Initlized Current Object:')
        self.eno=eno
        self.ename=ename
        print('\tEmp Number:{}'.format(self.eno))
        print('\tEmp Name:{}'.format(self.ename))
        print("-----------------------------------------------------")
    def __del__(self):
        print("GC calls  __del__()  for De-Allocating the Memory of Current Object")
        
#Main Program
print("Program Execution Started")
e1=Employee(10,"Rossum") # Object Creation --Makes the PVM to Call Constructor
e2=e1 # Deep Copy
e3=e1 # Deep Copy
print("No Longer Interested in Using the Memory space of e1 Object")
time.sleep(3)
e1=None  # Will GC calls its Destructor Forcefully?: NO bcoz Still e2 and e3 Points to object
print("No Longer Interested in Using the Memory space of e2 Object")
time.sleep(3)
del e2  # Will GC calls its Destructor Forcefully? :  NO bcoz Still e3 Points to object
print("No Longer Interested in Using the Memory space of e3 Object")
time.sleep(3)
e3=None  # Will GC calls its Destructor Forcefully?: Yes bcoz No Object points Memory space
print("Program Execution Ended")
time.sleep(5)