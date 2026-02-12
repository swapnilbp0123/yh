# Python program to find the second-smallest number in a list.
from ctypes.wintypes import SMALL_RECT

lst = [1,2,3,4,5]
print(lst)
lst2 = list(set(lst))
lst2.sort()
print(lst2[1])

print("-"*60)

lst = [1,2,3,4,5]
print(lst)
smallest = lst[0]
for i in lst:
    if i < smallest:
        smallest = i
print("Smallest = ",smallest)
