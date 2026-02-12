word = input("Enter the Word: ")
d = {}
for i in word:#MISSISSIPPI
    if i not in d:
        d[i] = 1
    else:
        d[i] = d[i]+1
print (d)