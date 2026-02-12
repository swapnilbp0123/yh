# Python program to generate and print a list except for the first 5 elements, where the values are square of numbers between 1 and 30 (both included).

lst = []
for i in range(1,31):
    lst.append(i**2)
print (lst)
updatedlst = lst[5:]
print(updatedlst)