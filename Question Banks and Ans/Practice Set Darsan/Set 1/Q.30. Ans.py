# Break a list into chunks of size N in Python
n = int(input("Enter What Size chunks You Wanted in List"))
lst = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
clst=[]
for i in range(0,len(lst),n):
    clst.append(lst[i:i+n])
print(clst)