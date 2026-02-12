#   Write a Python program to read a matrix from console and print the sum for each column. Accept matrix rows, columns and elements for each column separated with a space(for every row) as input from the user.
# 	Input rows: 2
# 	Input columns: 2
# 	Input number of elements in a row (1, 2, 3):
# 	1 2
# 	3 4
# 	sum for each column:
# 	4 6
ol = []
rows = int(input("Enter the number of rows: "))
columns = int(input("Enter the number of columns: "))
for i in range(rows):
    il = []
    for j in range(columns):
        il.append(int(input("Enter the {} values in row {}: ".format(j+1,i+1))))
    ol.append(il)
for i in ol:
    print(i)

for i in range(len(ol[0])):
    tot = 0
    for j in ol:
        tot = tot + j[i]
    print("Addition of {} column = {}".format(i,tot))