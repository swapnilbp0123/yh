#. Write a Python program to extract a given number of randomly selected elements from a given list.
	# Original list:
	# [1, 1, 2, 3, 4, 4, 5, 1]
	# Selected 3 random numbers of the above list:
	# [4, 4, 1]

sl = [1, 1, 2, 3, 4, 4, 5, 1]
ss = set(sl)
n = int(input("Howmany random elements you want to remove: "))
nl = []
i = 0
while i < n:
    nl.append(ss.pop())
    i += 1
print(nl)

#-----------------------------------------------------------------------
import random

sl = [1, 1, 2, 3, 4, 4, 5, 1]
rl = []
for i in range(3):
    rl.append(random.choice(sl))
print(rl)