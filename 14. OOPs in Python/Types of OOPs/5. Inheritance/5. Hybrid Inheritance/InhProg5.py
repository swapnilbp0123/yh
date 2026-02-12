# InhProg5.py
# Program to demonstrate working of hybrid inheritance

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
class C5(C2,C3,C4):
    def disp5(self):
        print("From Class C5 <--> Method 'disp5'")
class C6(C5):
    def disp6(self):
        print("From Class C6 <--> Method 'disp6'")

# Main Program
obj6 = C6() # Here obj6 C6 inherits method of class C1, C2, C3, C4, C5, C6
obj6.disp1()
obj6.disp2()
obj6.disp3()
obj6.disp4()
obj6.disp5()
obj6.disp6()