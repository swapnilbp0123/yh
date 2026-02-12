# Python program to find all the values in a list are greater than a specified number.
lst = [3, 7, 9, 2]
print(lst)
x = int(input("Enter a number: "))
nl = []
for i in lst:
    if i > x:
        nl.append(i)
print(nl)