# Write a Python program to iterate over two lists simultaneously.
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c', 'd', 'e', 'f']
i = 0
while i < len(list1):
    print(list1[i], list2[i])
    i = i + 1