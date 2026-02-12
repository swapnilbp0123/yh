#   Python program to sort each sublist of strings in a given list of lists.
# 	Original list:
# 	[[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]
# 	Sort the list of lists by length and value:
# 	[[0], [2], [0, 7], [1, 3], [9, 11], [13, 15, 17]]

given = [[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]
sorted = []
for i in given:
    i.sort()
    sorted.append(i)
print(sorted)