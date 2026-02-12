# Remove multiple elements from a list in Python
lst = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
print(lst)
n = int (input("Enter from where you want to remove: "))
en = int (input("Enter Till where you want to remove: "))

del lst[lst.index(n):lst.index(en)+1]
print(lst)