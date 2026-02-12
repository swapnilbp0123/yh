#Non-ConstEx.py
class Employee:
    def readempvals(self):
        self.eno=100
        self.name='RS'
        self.salary=5.6

#Main Program
e1=Employee()
print("content of e1=",e1.__dict__)
e1.readempvals() # Explcitly we are Calling readempvals()
print("content of e1=",e1.__dict__)