#   Python program to round the numbers of a given list, print the minimum and maximum numbers
#   and multiply the numbers by 5. Print the unique numbers in ascending order separated by space.
# 	Original list: [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
# 	Minimum value: 4
# 	Maximum value: 22
# 	Result:
# 	20 25 45 55 60 70 80 90 110
# Round numbers: [22, 4, 16, 9, 11, 12, 14, 5, 18]
# Minimum: 4
# Maximum: 22
# Multiply by 5: [110, 20, 80, 45, 55, 60, 70, 25, 90]
# Unique and sort: [20, 25, 45, 55, 60, 70, 80, 90, 110]

sl = [22.4, 4.0, 16.22, 9.1, 11.0, 12.22, 14.2, 5.2, 17.5]
print (sl)
rl = []
for i in sl:
    rl.append(round(i))
ml = []
st = int(input("enter starting number: "))
end = int(input("enter ending number: "))
for i in rl:
    if i in range(st, end+1):
        ml.append(i*5)
for i in ml:
    if ml.count(i)>1:
        ml.remove(i)
ml.sort()
print (ml)