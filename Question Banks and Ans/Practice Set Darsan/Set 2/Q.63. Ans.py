# Write a Python program to insert a given string at the beginning of all items in a list.
# 	Sample list : [1,2,3,4], string : emp
# 	Expected output : ['emp1', 'emp2', 'emp3', 'emp4']
sl = [1,2,3,4,5]
string = "emp"
newlst = []
for i in sl:
    newlst.append(string+str(i))
print(newlst)