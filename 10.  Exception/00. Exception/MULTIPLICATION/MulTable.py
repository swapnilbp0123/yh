# MulTable.py
from MulExcept import NegNumberError,ZeroError
def table(num):
    n=int(num) # converting str into int--where there is Possibility of raising ValueError
    if(n<0):
        raise NegNumberError
    elif(n==0):
        raise ZeroError
    else:
        print("-"*50)
        print("Mul Table for :{}".format(n))
        print("-" * 50)
        for i in range(1,11):
            print("\t{} x {} = {}".format(n,i,n*i))
        print("-" * 50)