#PolyEx1.py
class C1:
    def disp(self): # Original Method
        print("C1-Disp()-original")
class C2(C1):
    def disp(self): # Overridden Method
        print("C2-disp()-Overridden")
        super().disp() # Calling Super Class disp()

#Main Program
o2=C2()
o2.disp()