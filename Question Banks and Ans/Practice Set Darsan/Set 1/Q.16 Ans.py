# Python program to print all even numbers in a range
n = int(input("Till Where you need Even Numbers: "))
for i in range(2,n+1):
    if i % 2 == 0:
        print(i)