#   Write a Python program to decode a run-length encoded given list.
# 	Original encoded list:
# 	[[2, 1], 2, 3, [2, 4], 5, 1]
# 	Decode a run-length encoded said list:
# 	[1, 1, 2, 3, 4, 4, 5, 1]


given = [[2, 1], 2, 3, [2, 4], 5, 1]
nl = []
for i in given:
    if type(i) == list:
        for j in range(i[0]):
            nl.append(i[1])
    else:
        nl.append(i)
print(nl)