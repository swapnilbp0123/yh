#program for accepting any value and decide whether It is Palindrome or not
#SimpleIfEx1.py
value=input("Enter Any Value:")
if(value==value[::-1]):
    print("{} is Palindrome".format(value))
 if(value!=value[::-1]):
    print("{} is Not Palindrome".format(value))
print("Program Execution Completed")
