#Program for genarating Every letter of a Word
#WhileLoopEx4.py
word=input("Enter Any Word OR Line of Text:")
print("By using whle loop-Logic-1-Forward Direction with +VE Indices")
i=0
while(i<len(word)):
    print("\t{}".format(i,word[i]))
    i=i+1
print("By using whle loop-Logic-2-Forward Direction with -VE Indices")
i=-len(word)
while(i<=-1):
    print("\t{}".format(word[i]))
    i=i+1
print("By using whle loop-Logic-3-Backward Direction with +VE Indices")
i=len(word)-1
while(i>=0):
    print("\t{}".format(word[i]))
    i=i-1
print("By using whle loop-Logic-4-Backward Direction with -VE Indices")
i=-1
while(i>=-len(word)):
    print("\t{}".format(word[i]))
    i=i-1
