#Program for Demonstrating The Need of List Comprehension
#NotTupleCompEx1.py
lst=[10,20,-30,-40,50,-60,0,70,-80]
pslist=( val     for val in lst   if val>0   )  # Not tuple Comprehension
nslist=( val     for val in lst   if val<0  )  # not tupleList Comprehension
#here pslist and nslist are belongs to <class, generator>
#Convert generator object into set / list / tuple
print("List of Original Values={}".format(lst))
print("List of +Ve Values={}   Type={}".format(tuple(pslist),type(pslist)))
print("List of -Ve Values={}   Type={}".format(tuple(nslist),type(nslist)))