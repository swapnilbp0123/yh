#Program for Demonstrating How Gabage Collector Calls Its Destructor.
#DestEx4.py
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
print("No Longer Interested in Using the Memory space of e1 Object")
time.sleep(3)
e1=None  # Forceful Garbage Collection
time.sleep(3)
e2=Employee(20,"Travis") # Object Creation --Makes the PVM to Call Constructor
print("No Longer Interested in Using the Memory space of e2 Object")
time.sleep(3)
e2=None # Forceful Garbage Collection
time.sleep(3)
e3=Employee(30,"Kinney") # Object Creation --Makes the PVM to Call Constructor
print("No Longer Interested in Using the Memory space of e3 Object")
time.sleep(3)
e3=None  # Forceful Garbage Collection
time.sleep(3)
print("Program Execution Ended")