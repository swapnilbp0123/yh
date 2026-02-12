# Write a Python program to convert a list of multiple integers into a single integer.
# 		Sample list: [11, 33, 50]
# 		Expected Output: 113350

sl = [11, 33, 50]
print(sl)
op = ""
for i in sl:
    op = op + str(i)
print(int(op))