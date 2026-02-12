# program to print the numbers of a specified list after removing even numbers from it.

lst = [12, 3, 5, 8, 18, 20, 9, 10, 22, 13]
for i in lst:
    if i % 2 == 0:
        lst.remove(i)
    for i in lst:
        if i % 2 == 0:
            lst.remove(i)
print(lst)

print("-"*60)

lst = [12, 3, 5, 8, 18, 9, 10, 13]
nlst = []
for i in lst:
    if i % 2 == 1:
        nlst.append(i)
print(nlst)