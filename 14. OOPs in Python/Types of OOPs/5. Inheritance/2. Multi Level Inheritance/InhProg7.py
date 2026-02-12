# InhProg6.py
# Program to demonstrate working of multi level inheritance

class GrandParent:
    def getgrandparentval(self):
        self.gpval = int(input("Enter value for grand parent class: "))
class parent(GrandParent):
    def getparentval(self):
        self.pval = int(input("Enter value for parent class: "))
class child(parent):
    def __init__(self):
        self.getgrandparentval()
        self.getparentval()
        self.cval = int(input("Enter value for child class: "))

    def displayval(self):
        print(f"From class GrandParent <--> Value = {self.gpval}")
        print(f"From class Parent <--> Value = {self.pval}")
        print(f"From class Child <--> Value = {self.cval}")
        self.tot = self.cval + self.pval + self.gpval
        print(f"Tot from Child <--> Value = {self.tot}")

obj = child()
obj.displayval()