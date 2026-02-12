# Python program to count the number of strings where the string length is 2 or more and the first and last character are same from a given list of strings.
# 		Sample List : ['abc', 'xyz', 'aba', '1221']
# 		Expected Result : 2
lst = ['abc', 'xyz', 'aba', '1221']
count = 0
for i in lst:
    if len(i)>=3 and i[0] == i[-1]:
        count += 1
    else:
        pass
print(count)

# ------------------------- OR ---------------------------

lst1 = list(map(str,input("Enter the list of strings separated by comma:").split(",")))
val = list(filter(lambda x : True if len(x)>=3 and x[0] == x[-1] else False, lst1))
print(len(val))