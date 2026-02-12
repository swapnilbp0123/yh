# Python program to count the number of elements in a list within a specified range

lst = [5, 3, 8, 5, 2, 8, 9, 1, 3, 5]
print(lst)

l = int(input("Give me Lower Value: "))
h = int(input("Give me Higher Value: "))

count = 0
for i in lst:
    if l<= i <= h:
        print(i, end=" ")
        count += 1
print("")
print(f"count = {count}")
