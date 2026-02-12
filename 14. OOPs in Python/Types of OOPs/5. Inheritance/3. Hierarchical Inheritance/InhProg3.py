# InhProg3.py
# Program to demonstrate working of hierarchical inheritance

class C1:
    def disp1(self):
        print("From Class C1 <--> Method 'disp1'")
class C2(C1):
    def disp2(self):
        print("From Class C2 <--> Method 'disp2'")
class C3(C1):
    def disp3(self):
        print("From Class C3 <--> Method 'disp3'")
class C4(C1):
    def disp4(self):
        print("From Class C4 <--> Method 'disp4'")

# Main Program
obj2 = C2() # Here obj2 of type C2 inherits method of C1
obj2.disp1()
obj2.disp2()

obj3 = C3() # Here obj2 of type C3 inherits method of C1
obj3.disp1()
obj3.disp3()

obj4 = C4() # Here obj2 of type C4 inherits method of C1
obj4.disp1()
obj4.disp4()