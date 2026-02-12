# Write a Python program to create a list by concatenating a given list which range goes from 1 to n.
# 	Sample list : ['p', 'q']
# 	n = 5
# 	Sample Output : ['p1', 'q1', 'p2', 'q2', 'p3', 'q3', 'p4', 'q4', 'p5', 'q5']

lst = ['p', 'q']
output = []
n = int(input("Enter the range: "))
for i in range(1,n+1):
    for j in range(len(lst)):
        output.append(lst[j]+str(i))
print(output)