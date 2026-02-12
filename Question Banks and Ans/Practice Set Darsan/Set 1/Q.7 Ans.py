# Python program to find sum of elements in list
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sum = 0
for i in lst:
    sum += i
print(sum)

print("-"*50)

i = 0
sum = 0
while i < len(lst):
    sum = sum + lst[i]
    i = i + 1
print(sum)
print("-"*50)