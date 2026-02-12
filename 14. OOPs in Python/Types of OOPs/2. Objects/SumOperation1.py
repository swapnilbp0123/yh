#Program for compting sum of Two Numbers
#SumOperation.py
class Sum:
    def accept(self):
        self.a=float(input("Enter the first number: "))
        self.b=float(input("Enter the second number: "))
    def compute(self):
        self.c=self.a+self.b
    def display(self):
        print("First Value={}".format(self.a))
        print("Second Value={}".format(self.b))
        print("Sum={}".format(self.c))
#Main Program
so=Sum()
so.accept()
so.compute()
so.display()