# Python program to generate groups of five consecutive numbers in a list.
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
grp5 = []
for i in range(0, len(lst), 5):
    grp = lst[i:i+5]
    grp5.append(grp)

print(grp5)
for i in grp5:
    print(i)