# Python program to find the items starts with specific character from a given list.
# 		Expected Output:
# 		Original list:
# 		['abcd', 'abc', 'bcd', 'bkie', 'cder', 'cdsw', 'sdfsd', 'dagfa', 'acjd']
# 		Items start with a from the said list:
# 		['abcd', 'abc', 'acjd']
# 		Items start with d from the said list:
# 		['dagfa']
# 		Items start with w from the said list:
# 		[]

lst = ['abcd', 'abc', 'bcd', 'bkie', 'cder', 'cdsw', 'sdfsd', 'dagfa', 'acjd']
s = input('Enter from which character starting strs you want: ')
nd = {s:[]}
for i in lst:
    if i[0].startswith(s):
        nd[s].append(i)
if len(nd[s]) == 0:
    print ("there are no element in list which are starting from given character {}".format(s))
else:
    print (nd)