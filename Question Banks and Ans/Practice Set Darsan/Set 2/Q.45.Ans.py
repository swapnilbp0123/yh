# Python program to convert a pair of values into a sorted unique array.
pair1 = [10, 20, 30]
pair2 = [20, 40, 50]
uniq = []
for i in pair1:
    if i not in uniq:
        uniq.append(i)
for i in pair2:
    if i not in uniq:
        uniq.append(i)
print(uniq)

print("-"*60)

print(f"{list(set(pair1).union(set(pair2)))}")