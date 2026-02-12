# InhProg2.py
# Program to demonstrate working of multi level inheritance

class C1:
    def disp1(self):
        print("From Class C1 <--> Method 'disp1'")
class C2(C1):
    def disp2(self):
        print("From Class C2 <--> Method 'disp2'")
class C3(C2):
    def disp3(self):
        print("From Class C3 <--> Method 'disp3'")
class C4(C3):
    def disp4(self):
        print("From Class C4 <--> Method 'disp4'")

# Main Program
obj4 = C4() # Here obj4 of class C4 inherits methods of all base classes
obj4.disp1()
obj4.disp2()
obj4.disp3()
obj4.disp4()