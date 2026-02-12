#Program for Reading the Inputs from Key Board by using List Comprehension
#ListCompEx2.py
print("Enter List of Values separated by Space:")
nwlist=[ float(val)   for val in input().split() ]
print("Given Values=",nwlist)