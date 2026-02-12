# Write a Python program to move all zero digits to end of a given list of numbers.
# 	Expected output:
# 	Original list:
# 	[3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
# 	Move all zero digits to end of the said list of numbers:
# 	[3, 4, 6, 2, 6, 7, 6, 9, 10, 7, 4, 4, 5, 3, 2, 9, 7, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
from itertools import count

sl = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
print(sl)
for i in sl:
    if i == 0:
        sl.remove(i)
        sl.append(i)
print(sl)

print("-"*60)

sl = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
nl = []
count = 0
for i in sl:
    if i != 0:
        nl.append(i)
    else:
        count += 1
i = 0
while i < count:
    nl.append(0)
    i = i + 1
print(nl)