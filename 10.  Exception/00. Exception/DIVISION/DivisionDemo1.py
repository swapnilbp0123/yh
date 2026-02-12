#DivisionDemo1.py<---Main Program
from DivExcept import DivisionError
from Division import divop
try:
    a=float(input("Enter First number: "))
    b=float(input("Enter Second number: "))
    res=divop(a,b) # Function Call--gives either Result or exception
except DivisionError:
    print("\tDON'T ENTER ZERO FOR DEN..")
except ValueError:
    print("\tDON'T ENTER ALNUMS,STRS AND SYMBOLS")
else:
    print("Div={}".format(res))

#Phase-III: Handling the exception