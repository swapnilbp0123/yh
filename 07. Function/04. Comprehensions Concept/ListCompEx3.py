#Program for Reading the Inputs from Key Board by using List Comprehension
#ListCompEx3.py
nwlist=[ float(val)   for val in input("Enter List of Values separated by Space:").split() ]
print("Given Values=",nwlist)