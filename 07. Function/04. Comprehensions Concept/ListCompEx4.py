#Program for Reading the Inputs from Key Board by using List Comprehension
#ListCompEx4.py
nwlist=[ float(val)   for val in input("Enter List of Values separated by Space:").split()   if float(val)>0 ]
print("Given +VE Values=",nwlist)