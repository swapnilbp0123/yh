# Write a Python program to sum all the items in a list.
import functools
lst = [1,2,3,4,5,6,7,8,9]
sum = 0
for item in lst:
    sum += item
print(sum)

#---------------------------- OR -------------------------------

lst = [int(val) for val in input("Enter the list of numbers separated by comma: ").split(",")]
print("Your Entered List:",lst)
tot = functools.reduce(lambda x,y: x+y, lst)
print("Sum of all entered elements:",tot)