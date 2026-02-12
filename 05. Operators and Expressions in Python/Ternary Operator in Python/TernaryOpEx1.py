#Program for accepting a Value and decide Whether It is Palindrome or Not
#TernaryOpEx1.py
value=input("Enter Any Value:")
res= "Palindrome" if  value==value[::-1]  else  "Not Palindrome"
print("{} is {}".format(value,res))