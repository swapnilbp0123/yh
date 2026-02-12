# Python program to interchange first and last elements in a list

lst = [1,2,3,4,5,6,7,8,9]
lst[0]=lst[0]+lst[-1]
lst[-1]=lst[0]-lst[-1]
lst[0]=lst[0]-lst[-1]
print(lst)

print("-"*50)

lst = [1,2,3,4,5,6,7,8,9]
lst[0],lst[-1]=lst[-1],lst[0]
print(lst)