#program for Demonstrating the need of break stmt
#BreakStmtEx1.py
s="PYTHON"
print("By using for loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("I am from else part of for loop")
print("-------------------------------------")
#My Req: to disp oniy PYTH without using Indexing and Slicing Operations
for ch in s:  # s="PYTHON"
    if(ch=="O"):
        break
    print(ch,end="")
else:
    print("I am from else part of for loop")
print("\n-------------------------------------")