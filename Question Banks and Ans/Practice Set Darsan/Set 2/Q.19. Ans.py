# Python program to get the difference between the two lists.

lst1 = [1,2,3,4,5,75,4]
lst2 = [1,2,97,65,654,85,45,9]
lst3 = list(set(lst1).difference(set(lst2)))
print(lst3)