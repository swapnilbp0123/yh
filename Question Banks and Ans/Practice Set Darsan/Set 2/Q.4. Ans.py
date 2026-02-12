# Write a Python program to get the smallest number from a list.
import functools
lst = [91,23,4,2,426,3,2,67,8,542,452,2]
minnum = lst[1]
for i in lst:
    if minnum>i:
        minnum=i
print (minnum)

# ------------------------ OR -----------------------

inp = list(map(int,input("Enter all the numbers separated by comma: ").split(",")))
mini = functools.reduce(lambda x,y: x if x<y else y,inp)
print(mini)