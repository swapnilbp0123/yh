# Write a Python program to generate the combinations of n distinct objects taken from the elements of a given list.
# HINT
# Original list: [1, 2, 3, 4, 5, 6, 7, 8, 9] Combinations of 2 distinct objects: [1, 2] [1, 3] [1, 4] [1, 5] .... [7, 8] [7, 9] [8, 9]
sl = [1, 2, 3, 4, 1, 6, 7, 8, 9]
fl = []
i = 0
while i < len(sl)-1:
    j = i + 1
    while j < len(sl):
        fl.append([sl[i],sl[j]])
        j += 1
    i += 1
print(fl)