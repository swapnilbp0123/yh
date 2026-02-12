# Write a Python program to remove the K'th element from a given list, print the new list. Original list:
# 	[1, 1, 2, 3, 4, 4, 5, 1]
# 	After removing an element at the kth position of the said list:
# 	[1, 1, 3, 4, 4, 5, 1]
sl = [1, 1, 2, 3, 4, 4, 5, 1]
n = int(input("Of which index element you want to remove"))
sl.pop(n)
print(sl)