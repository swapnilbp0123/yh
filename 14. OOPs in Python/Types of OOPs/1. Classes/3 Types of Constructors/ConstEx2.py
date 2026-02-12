#ConstEx2.py
class Employee:
    def __init__(self,k,v ):
        print("I am from Parameterized Constructor")
        self.eno=k
        self.ename=v
        print("\tEmployee Number=", self.eno)
        print("\tEmployee Name=", self.ename)
        print("-" * 50)
#Main Program
e1=Employee(100,"Rossum") # Object Creation--Makes the PVM to Call Parameterized Constructor Implicitly
e2=Employee(200,"Travis") # Object Creation--Makes the PVM to Call Parameterized Constructor Implicitly
e3=Employee(300,"Ritche") # Object Creation--Makes the PVM to Call Parameterized Constructor Implicitly