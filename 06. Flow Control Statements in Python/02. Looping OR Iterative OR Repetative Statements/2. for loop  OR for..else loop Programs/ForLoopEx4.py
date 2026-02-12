#Program for ganarating Every letter of a Word
#ForLoopEx4.py
word=input("Enter Any Word OR Line of Text:")
print("By using for loop-Logic-1-Forward Direction ")
for ch in word:
    print("\t{}".format(ch))
print("By using for loop-Logic-2-Backward Direction ")
for ch in word[::-1]:
    print("\t{}".format(ch))
print("By using for loop-Logic-3-Forward Direction with +VE Indices ")
for i in range(len(word)):
    print("\t{}".format(word[i]))
print("By using for loop-Logic-4-Forward Direction with -VE Indices ")
for i in range(-len(word),0):
    print("\t{}".format(word[i]))
print("By using for loop-Logic-5-Backward Direction with +VE Indices ")
for i in range(len(word)-1,-1,-1):
    print("\t{}".format(word[i]))
print("By using for loop-Logic-6-Backward Direction with -VE Indices ")
for i in range(-1,-(len(word)+1),-1):
    print("\t{}".format(word[i]))