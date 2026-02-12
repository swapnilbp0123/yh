#program for Getting List of +Ve Values from list of values
#FilterEx1.py
def pos(val):
    return val>0

def neg(val):
    return val<0
#Main Program
lst=[10,-20,30,-40,50,-60,0,70,-80]
fobj1=filter(pos,lst) # Here fobj is an object of <class, filter>
fobj2=filter(neg,lst) # Here fobj is an object of <class, filter>
pslist=list(fobj1)
nslist=tuple(fobj2)
print("List of +Ve Values=",pslist)
print("List of -Ve Values=",nslist)