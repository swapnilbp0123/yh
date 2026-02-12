#program for Getting List of +Ve Values from list of values
#FilterEx3.py
print("Enter list of Values separated by comma:")
lst=[float(val) for val in input().split(",")]
pslist=list(filter(lambda k: k>0 , lst))
nslist=tuple(filter(lambda k: k<0 , lst))
print("List of +Ve Values=",pslist)
print("List of -Ve Values=",nslist)