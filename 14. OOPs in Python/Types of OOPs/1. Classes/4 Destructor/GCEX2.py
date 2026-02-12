#Program for Demonstrating How Gabage Collector Calls Its Destructor.
#GCEX2.py
import time,sys,gc
class Employee:
    def __init__(self,eno,ename):
        print('I am from Constructor Initlized Current Object:',id(self))
        self.eno=eno
        self.ename=ename
        print('\tEmp Number:{}'.format(self.eno))
        print('\tEmp Name:{}'.format(self.ename))
        print("-----------------------------------------------------")
    def __del__(self):
        global totmemspace
        print("GC calls  __del__()  for De-Allocating the Memory of Current Object:{}".format(id(self)))
        totmemspace=totmemspace-sys.getsizeof(self)
        print("\tAvailable Memory Space=",totmemspace)
        
#Main Program
print("Program Execution Started")
print("Initially,Is GC Running?=",gc.isenabled())
e1=Employee(10,"Rossum") # Object Creation --Makes the PVM to Call Constructor
e2=Employee(20,"Travis") # Object Creation --Makes the PVM to Call Constructor
e3=Employee(30,"Kinney") # Object Creation --Makes the PVM to Call Constructor
gc.disable()
print("Is GC is Running after disable()=",gc.isenabled())
#calculate the total memory space taken by an three emp objects
totmemspace=sys.getsizeof(e1)+sys.getsizeof(e2)+sys.getsizeof(e3)
print("Total Memory Space =",totmemspace)#144
print("Program Execution Ended")
time.sleep(6)
#Here GC calls Its Own destructor--Called Automatic Garbage Collection