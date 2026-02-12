# Python | Sort the values of first list using second list

fruits = ["apple", "banana", "cherry", "date", "elderberry","fig", "grape", "honeydew", "kiwi", "lemon","mango", "nectarine", "orange", "papaya", "quince"]
lst = [42, 7, 89, 23, 56, 15, 3, 78, 91, 34, 61, 10, 50, 5, 83]

zipped = zip(lst,fruits)

sz = sorted(zipped)

print(sz)