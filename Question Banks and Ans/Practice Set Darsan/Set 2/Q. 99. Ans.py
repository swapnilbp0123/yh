#   Python program to find the maximum and minimum values in a given heterogeneous list.
# 	Original list:
# 	['Python', 3, 2, 4, 5, 'version']
# 	Maximum and Minimum values in the said list:
# 	(5, 2)

sl = ['Python', 3, 2, 4, 5, 'version']
mx = 0
for i in sl:
    if type(i) == int and i >= mx:
        mx = i
mn = mx
for i in sl:
    if type(i) == int and i <= mn:
        mn = i
a = (mn,mx)
print(a)

#-------------------------------------------------------