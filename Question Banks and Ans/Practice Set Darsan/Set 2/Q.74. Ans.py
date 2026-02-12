#   Python program to pack consecutive duplicates of a given list elements into sublists.
# 	Original list:
# 	[0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]
# 	After packing consecutive duplicates of the said list elements into sublists:
# 	[[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
sl = [0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]
ans = []
nl = []
current = sl[0]
for i in range(1, len(sl)):
    if sl[i] == current:
        current = sl[i]
        nl.append(current)
        ans.append(sl[i])
        current = sl[i]

    else:
        nl.append(current)
print(nl)