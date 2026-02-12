#   Write a Python program to check whether all dictionaries in a list are empty or not.
# 	Sample list : [{},{},{}]
# 	Return value : True
# 	Sample list : [{1,2},{},{}]
# 	Return value : False
sl = [{},{},{}]
dec = True
for i in sl:
    if len(i) != 0:
        dec = False
        break
print (dec) if dec else print(False)