# Python program to get the frequency of the elements in a list.

lst = [5, 3, 8, 5, 2, 8, 9, 1, 3, 5, 7, 8, 9, 2, 3, 1, 5, 8, 7, 7, 6, 4, 3, 2, 5, 1, 0, 9, 8, 7, 6, 5]
un = list(set(lst))
i = 0
for i in un:
    print(f"{i} --> {lst.count(i)}")

print("-"*60)

occ={}
for i in lst:
    if i not in occ:
        occ[i] = 1
    else:
        occ[i] = occ[i]+1
print(occ)