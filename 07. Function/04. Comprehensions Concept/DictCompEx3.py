#Program for Reading the Inputs from Key Board by using List Comprehension
#DictCompEx3.py
nwlist={ val:len(val)   for val in input("Enter List of Words separated by space:").split() if len(val)>3}
print("Given List of words with length=",nwlist)