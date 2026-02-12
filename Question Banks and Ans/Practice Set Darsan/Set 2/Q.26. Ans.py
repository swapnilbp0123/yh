# python program to check whether two lists are circularly identical.
list1 = [1, 2, 3, 4, 5]
list2 = [3,4,5,2,1]
i = 1
rotated = []
dec = False
while i < len(list1):
    rotated = list1[i:] + list1[:i]
    if rotated == list2:
        dec = True
        break
    else:
        i += 1
print(dec)