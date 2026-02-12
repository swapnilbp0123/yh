# InhProg6.py
# Program to demonstrate working of single inheritance

class parent:
    def parentval(self):
        self.val1 = int(input("Enter the class C1 properties: "))
class child(parent):
    def childval(self):
        self.val2 = int(input("Enter the class C2 properties: "))
        self.tot = self.val1 + self.val2
    def disp(self):
        print("value 1 from class C1 --> {}".format(self.val1))
        print("value 2 from class C2 --> {}".format(self.val2))
        print("Tot from class C2 --> {}".format(self.tot))

# Main Program
obj2 = child()
obj2.parentval()
obj2.childval()
obj2.disp()