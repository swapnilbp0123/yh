# Python program to get unique values from a list.
lst = [1, 2, 2, 3, 4, 4, 5]
print(lst)
un = []
for i in lst:
    if i not in un:
        un.append(i)
    else:
        pass
print(un)