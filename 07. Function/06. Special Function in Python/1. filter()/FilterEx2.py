#program for Getting List of +Ve Values from list of values
#FilterEx2.py
def pos(val):
    return val>0
def neg(val):
    return val<0
#Main Program
print("Enter list of Values separated by comma:")
lst=[float(val) for val in input().split(",")]
pslist=list(filter(pos,lst))
nslist=tuple(filter(neg,lst))
print("List of +Ve Values=",pslist)
print("List of -Ve Values=",nslist)