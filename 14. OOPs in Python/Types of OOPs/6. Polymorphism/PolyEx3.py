#PolyEx3.py
class C1:
    def disp(self): # Original Method
        print("C1-Disp()-original")
class C2(C1):
    def disp(self): # Overridden Method
        print("C2-disp()-Overridden")
class C3(C2):
    def disp(self): # Overridden Method
        print("C3-disp()-Overridden")
        C1.disp(self)
        C2.disp(self)
#Main Program
o3=C3()
o3.disp()