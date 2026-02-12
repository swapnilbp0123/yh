# Write a Python program to clone or copy a list.
lst = [1,2,3,4,5]
print(lst)
slst = lst.copy()
print("Shallow Copied List",slst)
dlst = lst
print("Deep Copied List",dlst)