# Python function that takes two lists and returns True if they have at least one common member.
list1 = [1, 3, 5, 7, 9]
list2 = [2, 4, 6, 0, 4]
for i in list1:
    if i in list2:
        print(True)
        break
else:
    print(False)

# ------------------------- OR --------------------------

lst1 = list(map(int, input("enter numerics separated by comma:").split(",")))
lst2 = list(map(int, input("enter numerics separated by comma:").split(",")))
def checker(lst1, lst2):
    for i in lst1:
        if i in lst2:
            return True
        else:
            return False
res = checker(lst1, lst2)
print(res)