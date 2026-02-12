# Python program to find the list of words that are longer than n from a given list of words.
lst = ["apple", "is", "very", "delicious"]
print(lst)
n = int(input("Enter the length to filter words"))
for i in lst:
    if len(i) <= n:
        lst.remove(i)
        for i in lst:
            if len(i) <= n:
                lst.remove(i)
print(lst)

# ------------------------ OR -------------------------

lst = ["apple", "is", "very", "delicious"]
rlst = []
for i in lst:
    if len(i) >= n:
        rlst.append(i)
print(rlst)

# ------------------------ OR -------------------------

lst = [val for val in input("Enter the words to filter: ").split(",")]
k = int(input("enter length"))
newlst = list(filter(lambda x : len(x)>k, lst ))
print(newlst)