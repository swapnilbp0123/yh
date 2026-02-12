# InhProg1.py
# Program to demonstrate working of single inheritance

class c1:
    def disp1(self):
        print("From Class C1 <--> Method 'disp1'")

class c2(c1):
    def disp2(self):
        print("From Class C2 <--> Method 'disp2'")

# Main Program
obj2 = c2()
obj2.disp1() # Here obj2 of type c2 inherits c1 method disp1
obj2.disp2()