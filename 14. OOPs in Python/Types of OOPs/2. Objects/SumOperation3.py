#Program for compting sum of Two Numbers
#SumOperation3.py<--File Name and Module Name
class Sum:
    def accept(self):
        self.a=float(input("Enter the first number: "))
        self.b=float(input("Enter the second number: "))
    def compute(self):
        self.accept()
        self.c=self.a+self.b
        self.display()
    def display(self):
        print("First Value={}".format(self.a))
        print("Second Value={}".format(self.b))
        print("Sum={}".format(self.c))