# Write a Python program to find missing and additional values in two lists.
# 	Sample data : Missing values in second list: b,a,c
# 	Additional values in second list: g,h

lst1 = ['a', 'b', 'c', 'd', 'e']
lst2 = ['d', 'e', 'f', 'g', 'h']
mv = list(set(lst1).difference(set(lst2)))
av = list(set(lst2).difference(set(lst1)))
print("Missing values in second list:",mv)
print("Additional values in second list:",av)

print("-"*60)

lst1 = ['a', 'b', 'c', 'd', 'e']
lst2 = ['d', 'e', 'f', 'g', 'h']
mv = []
av = []
for i in lst1:
    if i not in lst2:
        mv.append(i)
for j in lst2:
    if j not in lst1:
        av.append(j)
print("Missing values in second list:",mv)
print("Additional values in second list:",av)