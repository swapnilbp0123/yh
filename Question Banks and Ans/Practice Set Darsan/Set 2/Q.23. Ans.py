# Write a Python program to flatten a shallow list.

slst = [1, 2, [3, 4], 5, [6, 7]]
print(slst)

nl = []
for i in slst:
    if type(i) != list:
        nl.append(i)
    else:
        for j in i:
            nl.append(j)
print(nl)