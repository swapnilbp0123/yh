#   Python program to extract common index elements from more than one given list.
# 	Original lists:
# 	[1, 1, 3, 4, 5, 6, 7]
# 	[0, 1, 2, 3, 4, 5, 7]
# 	[0, 1, 2, 3, 4, 5, 7]
# 	Common index elements of the said lists:
# 	[1, 7]

sl1 = [1, 1, 3, 4, 5, 6, 7]
sl2 = [0, 1, 2, 3, 4, 5, 7]
sl3 = [0, 1, 2, 3, 4, 5, 7]

cl = []
for i in range(len(sl1)):
    if sl1[i] == sl2[i] == sl3[i]:
        cl.append(sl1[i])
print(cl)