#MulTableDemo.py<---Main Program
from MulExcept import NegNumberError,ZeroError
from MulTable import table
while(True):
    try:
        n=input("Enter a Number for Generating Mul Table:")
        table(n) # Function Call
    except NegNumberError:
        print("\tDon't enter -VE Number for Mul Table--try again")
    except ZeroError:
        print("\tDon't enter ZERO for Mul Table--try again")
    except ValueError:
        print("\tDon't enter Non-Int Values for Mul Table--try again")
    except:
        print("\tooopps some thing went wrong")
    else:
        break