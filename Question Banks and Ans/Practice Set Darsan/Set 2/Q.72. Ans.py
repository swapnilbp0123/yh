# Python program to flatten a given nested list structure.
# Original list: [0, 10, [20, 30], 40, 50, [60, 70, 80], [90, 100, 110, 120]]
# Flatten list:
# [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]
sl = [0, 10, [20, 30], 40, 50, [60, 70, 80], [90, 100, 110, 120]]
nl = []
for i in sl:
    if type(i) == int:
        nl.append(i)
    else:
        for j in i:
            nl.append(j)
print(nl)