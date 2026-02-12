# # Python program to print all odd numbers in a range
n = int(input("Till Where you need Even Numbers: "))
for i in range(1,n+1):
    if i % 2 == 1:
         print(i)