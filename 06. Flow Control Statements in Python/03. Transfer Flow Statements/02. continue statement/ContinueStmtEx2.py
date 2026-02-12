#Program for demonstrating the Need of continue statement
#ContinueStmtEx2.py
s="PYTHON"
print('By using while loop')
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("i am from else part while loop")
print("----------------------------------------")
#My Req: PYHON
i=0
while(i<len(s)): # s="PYTHON"
    if(s[i]=="T"):
        i = i + 1
        continue
    print("{}".format(s[i]),end="")
    i=i+1
else:
    print()
    print("i am from else part while loop")
print("----------------------------------------")