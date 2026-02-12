#PolyEx2.py
class C1:
    def disp(self): # Original Method--One Form
        print("C1-Disp()-original")
class C2(C1):
    def disp(self): # Overridden Method--Multiple forms
        print("C2-disp()-Overridden")
        super().disp()
class C3(C2):
    def disp(self): # Overridden Method--Multiple forms
        print("C3-disp()-Overridden")
        super().disp()
#Main Program
o3=C3()
o3.disp()