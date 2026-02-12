# Write a Python program to compute the difference between two lists.
# Sample data: ["red", "orange", "green", "blue", "white"], ["black", "yellow", "green", "blue"]
# Expected Output:
# 	Color1-Color2: ['white', 'orange', 'red']
# 	Color2-Color1: ['black', 'yellow']

sl1 = ["red", "orange", "green", "blue", "white"]
sl2 = ["black", "yellow", "green", "blue"]

Color1_Color2 = []
Color2_Color1 = []
for i in sl1 :
    if i not in sl2:
        Color1_Color2.append(i)
for i in sl2 :
    if i not in sl1:
        Color2_Color1.append(i)
print(Color1_Color2)
print(Color2_Color1)

print("-"*60)

print(list(set(sl1).difference(set(sl2))))
print(list(set(sl2).difference(set(sl1))))