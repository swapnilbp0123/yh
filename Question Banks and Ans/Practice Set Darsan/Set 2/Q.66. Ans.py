# Write a Python program to find the list in a list of lists whose sum of elements is the highest.
# 	Sample lists: [1,2,3], [4,5,6], [10,11,12], [7,8,9]
# 	Expected Output: [10, 11, 12]

sl = [[1,2,3], [4,5,6], [10,11,12], [7,8,9]]
max = 0
for i in sl:
    j = 0
    sum = 0
    while j < len(i):
        sum += i[j]
        j += 1
        if sum > max:
            max = sum
for i in sl:
    j = 0
    sum = 0
    while j < len(i):
        sum += i[j]
        j += 1
        if sum == max:
            print(i)
            break