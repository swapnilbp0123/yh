#program for Demonstrating the need of break stmt
#BreakStmtEx3.py
s="MISSISSIPPI"
print("By using while loop")
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("I am from else part of while loop")
print("-------------------------------------")
#My Req: to disp only MISS without using Indexing and Slicing Operations
i=0
ctr=0
while(i<len(s)):  # s="MISSISSIPPI"
    if(s[i]=="I"):
        ctr=ctr+1
        if(ctr==2):
            break
    print(s[i],end="")
    i=i+1
else:
    print("I am from else part of while loop")
print("\n-------------------------------------")