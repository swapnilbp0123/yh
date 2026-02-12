# Python | Multiply all numbers in the list
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
mul = 1
for i in lst:
    mul *= i
print(mul)

print("-"*50)

i = 0
mul = 1
while i < len(lst):
    mul = mul * lst[i]
    i = i + 1
print(mul)
print("-"*50)