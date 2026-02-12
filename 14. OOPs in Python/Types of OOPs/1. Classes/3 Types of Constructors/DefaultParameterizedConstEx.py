#DefaultParameterizedConstEx.py
class Test:
    def __init__(self,a=1,b=2):
        print("I am from Default / Parameterized Constructor")
        self.a=a
        self.b=b
        print("\tVal of a=",self.a)
        print("\tVal of b=",self.b)
        print("----------------------------------")

#Main Program
 t1=Test() # Object Creation--Makes the PVM to Call Default Const
t2=Test(10,20) # Object Creation--Makes the PVM to Call Parameterized Const
t3=Test(100,200) # Object Creation--Makes the PVM to Call Parameterized Const
t4=Test(100) # Object Creation--Makes the PVM to Call Parameterized Const
t5=Test(b=200) # Object Creation--Makes the PVM to Call Parameterized Const
t6=Test(b=2000,a=1000) # Object Creation--Makes the PVM to Call Parameterized Const