# Write a Python program to multiply all the items in a list.
import functools
lst = [1,2,3,4,5,6,7,8,9]
mul = 1
for item in lst:
    mul *= item
print(mul)

#------------------------- OR -----------------------------

lst = list(map(int,input("Enter the list numbers separated by comma: ").split(",")))
print(lst)
mul = functools.reduce(lambda a,b: a*b,lst)
print(mul)