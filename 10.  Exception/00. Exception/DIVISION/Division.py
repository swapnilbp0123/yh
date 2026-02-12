#Division.py<---Module Name
from DivExcept import DivisionError
def divop(a,b):
    if(b==0):
        raise DivisionError
    else:
        return a/b

#Phase-II: Development Business  Logic- where we HIT Programmer Defined exception