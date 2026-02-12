#Program for demonstrating the Need of continue statement
#ContinueStmtEx4.py
s="PYTHON"
print('By using for loop')
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part for loop")
print("----------------------------------------")
#My Req: PTON
for ch in s: # s="PYTHON"
    if(ch in ["Y","H"]):
        continue
    print("{}".format(ch),end="")
else:
    print()
    print("i am from else part for loop")
print("----------------------------------------")