# Python program to create a list of empty dictionaries.
n = int(input("How many dict you want in list: "))
lst = []
for i in range(n):
    lst.append({})

print(lst)