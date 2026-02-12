# Write a Python program to create a multidimensional list (lists of lists) with zeros.
# Multidimensional list: [[0, 0], [0, 0], [0, 0]]
il= int(input("enter how many inner list you want: "))
lil= int(input("of what length inner list you want: "))
ol = []
for i in range(il):
    inner = []
    for j in range(lil):
        inner.append(0)
    ol.append(inner)
print(ol)