#   Write a Python program to read a square matrix from console and print the sum of matrix
#   primary diagonal. Accept the size of the square matrix and elements for each column separated
#   with a space (for every row) as input from the user.
# 	Input the size of the matrix: 3
# 	2 3 4
# 	4 5 6
# 	3 4 7
# 	Sum of matrix primary diagonal:
# 	14
ol = []
rows = int(input("Enter the number of rows and columns: "))
for i in range(rows):
    il = []
    for j in range(rows):
        il.append(int(input("Enter the {} values in row {}: ".format(j+1,i+1))))
    ol.append(il)
for i in ol:
    print(i)
tot = 0
for i in range(rows):
    tot += ol[i][i]
print("Sum of digonal Elements =",tot)