# InhProg8.py
# Program to demonstrate working of hierarchical inheritance

class parent:
    def getpval(self):
        self.pval = int(input("Enter Parent Value: "))

class child1(parent):
    def getchild1val(self):
        self.getpval()
        self.child1val = int(input("Enter Child 1 Value: "))

    def dispchild1(self):
        self.getchild1val()
        print(f"From class Parent <--> Value = {self.pval}")
        print(f"From class Child 1 <--> Value = {self.child1val}")
        self.tot = self.pval + self.child1val
        print(f"From class Child 1 <--> Value = {self.tot}")

class child2(parent):
    def getchild2val(self):
        self.getpval()
        self.child2val = int(input("Enter Child 2 Value: "))


    def dispchild2(self):
        self.getchild2val()
        print(f"From class Parent <--> Value = {self.pval}")
        print(f"From class Child 1 <--> Value = {self.child2val}")
        self.tot = self.pval + self.child2val
        print(f"From class Child 1 <--> Value = {self.tot}")

# Main Program
obj1 = child1()
obj1.dispchild1()
obj2 = child2()
obj2.dispchild2()