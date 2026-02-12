# Python program to print all negative numbers in a range
n= int(input("Enter Starting Numeber: "))
en= int(input("Enter Ending Numeber: "))
for i in range(n,en+1):
    if i < 0:
        print(i)