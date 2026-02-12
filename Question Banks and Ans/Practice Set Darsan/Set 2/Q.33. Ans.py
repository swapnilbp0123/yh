# Python program to generate all sublists of a list.
lst = [1,2,3,4,5]
n = len(lst)

for i in range(n):
    for j in range(i+1,n+1):
        print(lst[i:j])