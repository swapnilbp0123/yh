#InhProg9.py
class GrandParent(object):
    def getgrandparentprop(self):
        self.gpp=float(input("Enter Grand Parernt Property:"))
class Parent:
    def getparentprop(self):
        self.pp=float(input("Enter Parernt Property:"))
class Child(GrandParent,Parent):
    def getchildprop(self):
        self.cp=float(input("Enter Child Property:"))
    def totprop(self):
        self.getgrandparentprop()
        self.getparentprop()
        self.getchildprop()
        self.tp=self.gpp+self.pp+self.cp
        print("\tGrand Parent Property={}".format(self.gpp))
        print("\tParent Property={}".format(self.pp))
        print("\tChild Property={}".format(self.cp))
        print("\tTotal Property={}".format(self.tp))

#Main Program
co=Child()
co.totprop()
