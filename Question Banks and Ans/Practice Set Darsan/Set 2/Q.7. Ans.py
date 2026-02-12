# Write a Python program to remove duplicates from a list.
import functools
lst = [1,2,1,2,1,2,4,3,2,2,2,2,2,2,2,2,2,4,3,2,5,3]
print(lst)

for i in lst:
    if lst.count(i) >= 2:
        lst.remove(i)
    for i in lst:
        if lst.count(i) >= 2:
            lst.remove(i)
print(lst)

# ------------------------ OR -------------------------

lst = [1,2,1,2,1,2,4,3,2,2,2,2,2,2,2,2,2,4,3,2,5,3]
print(lst)
unique = []
for i in lst:
    if i not in unique:
        unique.append(i)
print(unique)