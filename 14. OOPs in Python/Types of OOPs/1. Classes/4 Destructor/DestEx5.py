#Program for Demonstrating How Gabage Collector Calls Its Destructor.
#DestEx5.py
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
print("Program Execution Ended")
time.sleep(5)