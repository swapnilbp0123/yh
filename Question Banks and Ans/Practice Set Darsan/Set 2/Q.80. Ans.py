#   Write a Python program to insert an element at a specified position into a given list.
# 	Original list:
# 	[1, 1, 2, 3, 4, 4, 5, 1]
# 	After inserting an element at kth position in the said list:
# 	[1, 1, 12, 2, 3, 4, 4, 5, 1]
sl = [1, 1, 2, 3, 4, 4, 5, 1]
print(sl)
n = int(input("In which index you want insert element: "))
k = int(input("What element You want to insert: "))
sl.insert(n,k)
print(sl)