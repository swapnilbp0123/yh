# Python program to sort a given list of lists by length and value.
# Original list:
# [[2], [0], [1, 3], [0, 7], [9, 11], [13, 15, 17]]
# Sort the list of lists by length and value:
# [[0], [2], [0, 7], [1, 3], [9, 11], [13, 15, 17]]

import functools

given = [[1, 3], [1,23,32,12],[0, 7], [9, 11],[2], [0],  [13, 15, 17]]
given.sort()
sorted1 = sorted(given, key = lambda x: len(x))
print (sorted1)

#-------------------------------------------------------------------------

given = [[1, 3], [1,23,32,12],[0, 7], [9, 11],[2], [0],  [13, 15, 17]]
sorted1 = sorted(given, key = lambda x: (len(x),x))
print (sorted1)