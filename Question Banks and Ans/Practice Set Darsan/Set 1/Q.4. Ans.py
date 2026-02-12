# Python | Ways to check if element exists in list

n = int(input("Enter The Element You want to check is in list or not: "))
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(lst)
if (lst.count(n)<=0):
    print("Element Not Found")
else:
    print("Element Is In The List")