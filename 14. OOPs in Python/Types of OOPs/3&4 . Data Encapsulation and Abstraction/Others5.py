#Program for Demonstrating the concept of Data Abstraction
#Others5.py
#This Program will not Execute bcoz following Reason
#ImportError: cannot import name 'Account' from 'Account5'
from Account5 import Account
ac=Account() # Object Creation
ac.getaccdet()
print("-"*50)
print("Account Number=",ac.acno)
print("Account Holder Name=",ac.cname)
print("Account Balance=",ac.bal)
print("Account Pin=",ac.pin)
print("Account Branch Name=",ac.bname)
print("-"*50)