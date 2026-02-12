#   Write a Python program to Zip two given lists of lists.
# 	Original lists:
# 	[[1, 3], [5, 7], [9, 11]]
# 	[[2, 4], [6, 8], [10, 12, 14]]
# 	Zipped list:
# 	[[1, 3, 2, 4], [5, 7, 6, 8], [9, 11, 10, 12, 14]]
sl1 = [[1, 3], [5, 7], [9, 11]]
sl2 = [[2, 4], [6, 8], [10, 12, 14]]
fl = []
for i in range(len(sl1)):
    tl = sl1[i] + sl2[i]
    fl.append(tl)
print(fl)