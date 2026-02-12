# InhProg4.py
# Program to demonstrate working of multiple inheritance

class C1:
    def disp1(self):
        print("From Class C1 <--> Method 'disp1'")
class C2:
    def disp2(self):
        print("From Class C2 <--> Method 'disp2'")
class C3:
    def disp3(self):
        print("From Class C3 <--> Method 'disp3'")
class C4(C1, C2, C3):
    def disp4(self):
        print("From Class C4 <--> Method 'disp4'")

# Main Program
obj4 = C4() # Here obj4 of type C4 inherits method of class C1, C2, C3, C4
obj4.disp1()
obj4.disp2()
obj4.disp3()
obj4.disp4()