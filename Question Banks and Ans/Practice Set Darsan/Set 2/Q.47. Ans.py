# program to insert an element before each element of a list.
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
for i in range (0,len(lst)*2,2):
    lst.insert(i,"*")
print(lst)

print("-"*60)

lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
nlst = []
for i in range (0,len(lst)):
    nlst.append("*")
    nlst.append(lst[i])
print(nlst)