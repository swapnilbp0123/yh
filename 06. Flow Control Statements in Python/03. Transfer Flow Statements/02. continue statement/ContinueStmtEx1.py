#Program for demonstrating the Need of continue statement
#ContinueStmtEx1.py
s="PYTHON"
print('By using for loop')
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part for loop")
print("----------------------------------------")
#My Req: PYHON
for ch in s: # s="PYTHON"
    if(ch in ["T","O"]):
        continue 
    print("{}".format(ch),end="")  
else:
    print("\nI am from else part for loop")
print("----------------------------------------")