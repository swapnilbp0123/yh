#ParameterizedConstEx.py
class Test:
    def __init__(self,s,p):
        print("I am from Parameterized Constructor")
        self.a=s
        self.b=p
        print("\tVal of a=", self.a)
        print("\tVal of b=", self.b)
        print("----------------------------------")

#Main Program
t1=Test(10,20) # Object Creation
t2=Test(100,200) # Object Creation
t3=Test(1000,2000) # Object Creation