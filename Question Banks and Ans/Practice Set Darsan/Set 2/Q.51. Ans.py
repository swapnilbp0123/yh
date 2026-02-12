# Write a Python program to split a list every Nth element.
# 	Sample list: ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
# 	Expected Output: [['a', 'd', 'g', 'j', 'm'], ['b', 'e', 'h', 'k', 'n'], ['c', 'f', 'i', 'l']]

sl = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
print(sl)
n = int(input("Enter The Element to Split: "))
grps = []
for i in range(n):
    grp = []
    for j in range(i,len(sl),n):
        grp.append(sl[j])
    grps.append(grp)
print(grps)

print("-"*60) # ------------------------------------------------------------------------------

sl = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
grps = []
for i in range(n):
    grp = sl[i::n]
    grps.append(grp)
print(grps)