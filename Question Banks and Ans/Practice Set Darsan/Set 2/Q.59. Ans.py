# Python program to check whether the n-th element exists in a given list.
lst = [10, 20, 30, 40, 50]
n = int (input("Enter a number: "))
if n >= len(lst):
    print("No Element at the {} spot in list.".format(n))
else:
    print("{} is the Element Exist at {} spot in list.".format(lst[n-1],n))