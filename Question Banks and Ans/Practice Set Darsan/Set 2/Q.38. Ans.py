# Python program to change the position of every n-th value with the (n+1)th in a list.
# 	Sample list: [0,1,2,3,4,5]
# 	Expected Output: [1, 0, 3, 2, 5, 4]


sl = [0,1,2,3,4,5,6,7]
ol = []
i = 0
while i < len(sl):
    if i + 1 < len(sl):
        ol.append(sl[i+1])
        ol.append(sl[i])
        i += 2
    else:
        ol.append(sl[i])
        i += 1
print(ol)

print("-"*60)