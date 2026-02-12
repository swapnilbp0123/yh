#InhProg7.py
class Parent:
    def getparentprop(self):
        self.pp=float(input("Enter Parernt Property:"))
class Child(Parent):
    def getchildprop(self):
        self.cp=float(input("Enter Child Property:"))
    def totprop(self):
        self.getparentprop()
        self.getchildprop()
        self.tp=self.pp+self.cp
        print("\tParent Property={}".format(self.pp))
        print("\tChild Property={}".format(self.cp))
        print("\tTotal Property={}".format(self.tp))

#Main Program
co=Child()
co.totprop()
