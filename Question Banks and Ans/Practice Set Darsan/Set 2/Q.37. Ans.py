# Python program to find common items from two lists.
list1 = ['apple', 'banana', 'mango', 'grapes']
list2 = ['banana', 'kiwi', 'grapes', 'melon']
cmn = []
for i in list1:
    if i in list2:
        cmn.append(i)
print(cmn)

print("-"*60)

list1 = ['apple', 'banana', 'mango', 'grapes']
list2 = ['banana', 'kiwi', 'grapes', 'melon']
cmn = list(set(list1).intersection(set(list2)))
print(cmn)

print("-"*60)

list1 = ['apple', 'banana', 'mango', 'grapes']
list2 = ['banana', 'kiwi', 'grapes', 'melon']
cmn = list(set(list1)&(set(list2)))
print(cmn)