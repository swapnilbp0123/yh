# Python program to append a list to the second list.

lst = [1,2,3,4,5]
lst2 = [6,7,8,9,10]
print(lst)
print(lst2)
newlst = lst + lst2
print(newlst)
print("-"*60)
lst.extend(lst2)
print(lst)