# Write a Python program to create a 3X3 grid with numbers.
# 	3X3 grid with numbers:
# 	[[1, 2, 3], [1, 2, 3], [1, 2, 3]]
ol = []
for i in range(1,4):
    il = []
    for j in range(1,4):
        il.append(j)
    ol.append(il)
print(ol)