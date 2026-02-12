# Write a Python program to extend a list without append.
# 	Sample data: [10, 20, 30]
# 	[40, 50, 60]
# 	Expected output : [40, 50, 60, 10, 20, 30]

ta = [10, 20, 30]
sl = [40, 50, 60]
sl.extend(ta)
print(sl)

print("-"*60)

ta = [10, 20, 30]
sl = [40, 50, 60]
for i in ta:
    sl.insert(len(sl),i)
print(sl)