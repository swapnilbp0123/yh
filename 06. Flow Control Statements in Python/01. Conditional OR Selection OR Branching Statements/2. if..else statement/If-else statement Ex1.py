#program for accepting any value and decide whether It is Palindrome or not
#IfEleseStmtEx1.py
value=input("Enter Any Value:")
if(value==value[::-1]):
    print("{} is Palindrome".format(value))
else:
    print("{} is Not Palindrome".format(value))
print("Program Execution Completed")
