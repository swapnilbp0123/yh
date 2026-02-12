#program for Demonstrating the need of break stmt
#BreakStmtEx2.py
s="PYTHON"
print("By using while loop")
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("I am from else part of while loop")
print("-------------------------------------")
#My Req: to disp oniy PYTH without using Indexing and Slicing Operations
i=0
while(i<len(s)):  # s="PYTHON"
    if(s[i]=="O"):
        break
    print(s[i],end="")
    i=i+1
else:
    print("I am from else part of for loop")
print("\n-------------------------------------")