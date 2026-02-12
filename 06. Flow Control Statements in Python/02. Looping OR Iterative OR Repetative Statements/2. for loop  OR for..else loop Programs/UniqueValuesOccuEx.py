#program for Getting Unique Values from given word
#UniqueValuesOccuEx.py
word=input("Enter Word:")
print("Given Word=",word) # "MISSISSIPPI"
uw=set(word)
print("".join(sorted(uw)))
print("-----------------OR----------------------")
ulist=[]
for ch in word:
    if ch not in ulist:
        ulist.append(ch)
else:
    s=""
    for ch in ulist:
        s=s+ch
    else:
        print(s)

