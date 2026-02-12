# Python program to swap two elements in a list

n= int(input("Enter the Index of Element You Want to Swap: "))
n2 = int(input("Enter the Index of Element You Want to Swap With: "))

lst = [1,2,3,4,5,6,7,8,9,10]

lst[n],lst[n2] = lst[n2],lst[n]

print(lst)