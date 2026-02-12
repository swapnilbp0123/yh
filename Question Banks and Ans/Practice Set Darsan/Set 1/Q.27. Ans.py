# Python | Program to print duplicates from a list of integers
lst = [1,1,2,3,4,5,3,76,3,2,34,3,1,76,34,3]
print(lst)
lst2 =[]
for i in lst:
    if lst.count(i) >= 2:
        if i in lst2:
            pass
        else:
            lst2.append(i)
print(lst2)