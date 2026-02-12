#ConstEx1.py
class Employee:
    def __init__(self):
        print("I am from Default Constructor")
        self.eno=100
        self.ename="RS"
        print("\tEmployee Number=",self.eno)
        print("\tEmployee Name=",self.ename)
        print("-"*50)
        
#Main Program
e1=Employee() # Object Creation--Makes the PVM to Call Default Constructor Implicitly
e2=Employee() # Object Creation--Makes the PVM to Call Default Constructor Implicitly
e3=Employee() # Object Creation--Makes the PVM to Call Default Constructor Implicitly