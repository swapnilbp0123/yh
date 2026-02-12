#   Write a Python program to split a given list into two parts where the length of the first part of the list is given.
# 	Original list:
# 	[1, 1, 2, 3, 4, 4, 5, 1]
# 	Length of the first part of the list: 3
# 	Splited the said list into two parts:
# 	([1, 1, 2], [3, 4, 4, 5, 1])
sl = [1, 1, 2, 3, 4, 4, 5, 1]
fl = []
n = int(input("Of which length you want first part"))
tl = sl[0:n]
Remaining = sl[n:]
fl.append(tl)
fl.append(Remaining)
print(tuple(fl))

print("-"*60)

print((sl[0:n],sl[n:]))