# Python program to find the second largest number in a list.
lst = [1,2,3,4,5,6,7,8,9]
print(lst)
l = list(set(lst))
l.sort()
print(l[-2])

print("-"*60)

lst = [9,8,7,6,5]
largest = lst[0]
second = 0
for i in lst:
    if i > largest:
        second = largest
        largest = i
    elif i != largest:
        if  i > second:
            second = i
print(second)