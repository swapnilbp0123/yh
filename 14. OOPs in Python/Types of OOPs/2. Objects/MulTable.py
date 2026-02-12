#MulTable.py
class MulTable:
    def getN(self):
        while(True):
            try:
                self.n=int(input("Enter the Numerical Integer Value: "))
            except ValueError:
                print("Don't Enter alnums,strs and symbols for Num-Int Value-try again")
            else:
                break
    def table(self):
        self.getN()
        if(self.n<=0):
            print("\t{} Is Invalid Input".format(self.n))
        else:
            print("Mul Table for {}".format(self.n))
            for i in range(1,11):
                print("\t{} x {} = {}".format(self.n,i,self.n*i))
#Main Program
mo=MulTable()
mo.table()