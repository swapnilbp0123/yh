#program for getting Number of Occurences of Every letter of word
#NumberOfOccurencesEx1.py
word=input("Enter Word:")
print("Given Word=",word) # "MISSISSIPPI"
d={}
for ch in word:
    if ch not in d and not ch.isspace():
        d[ch]=1
    elif not ch.isspace():
        d[ch]=d[ch]+1
else:
    print(d)
