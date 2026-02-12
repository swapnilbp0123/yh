# Python program to find the second-largest number in a list

lst = [192,345,53,2,1,4,543,55,2,23,42,21,443,3342]
lst2 = list(set(lst))
lst2.sort()
print(lst2[-2])