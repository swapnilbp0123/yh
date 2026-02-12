# Write a Python program to get the largest number from a list.
import functools
lst = [91,23,4,2,426,3,2,67,8,542,452,2]
maxnum = lst[1]
for i in lst:
    if maxnum<i:
        maxnum=i
print (maxnum)

#---------------------- OR -----------------------

inp = list(map(int,input("Enter all the numbers separated by comma: ").split(",")))
maxi = functools.reduce(lambda x,y: x if x>y else y,inp)
print(maxi)