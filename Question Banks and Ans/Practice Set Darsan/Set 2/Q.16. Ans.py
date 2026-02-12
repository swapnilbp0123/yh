# Python program to generate and print a list of first and last 5 elements where the values are square of numbers between 1 and 30 (both included).

lst = []
f5 = []
l5 = []
i = 1
while i < 31:
    lst.append(i**2)
    i += 1
else:
    print(lst)
    for i in lst:
        if lst.index(i) < 6:
            f5.append(i)
        else:
            if lst.index(i) > 24:
                l5.append(i)
            else:
                pass
    else:
        print(f5)
        print(l5)

print("-"*60)

f5 = lst[:5]
l5 = lst[-5:]
print(f5)
print(l5)