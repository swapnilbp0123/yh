# program to find a tuple, the smallest second index value from a list of tuples.

lst = [(1, 9), (2, 5), (3, 7), (4, 2)]
smallest = lst[0][1]
tpl = lst[0]
for item in lst:
    if item[1] < smallest:
        smallest = item[1]
        tpl = item
print(tpl)