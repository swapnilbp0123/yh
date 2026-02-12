#Program for Demonstrating How Garbage Collector Calls Its Destructor.
#No-DestEx.py
class Employee:
    def __init__(self,eno,ename):
        print('I am from Constructor')
        self.eno=eno
        self.ename=ename
        print('\tEmp Number:{}'.format(self.eno))
        print('\tEmp Name:{}'.format(self.ename))
        print("-----------------------------------------------------")

#Main Program
print("Program Execution Started")
e1=Employee(10,"Rossum") # Object Creation --Makes the PVM to Call Constructor
e2=Employee(20,"Travis") # Object Creation --Makes the PVM to Call Constructor
e3=Employee(30,"Kinney") # Object Creation --Makes the PVM to Call Constructor
print("Program Execution Ended")
#Here GC calls Its Own destructor--Called Automatic Garbage Collection