#Program for demonstrating the need of 'global' keyword
#GlobalKwdEx1.py
def increment():
	global a
	a=a+1

def modifyval():
	global a
	a=a*2

#Main Program
a=10 # Here 'a' is called Global Variable
print("In Main Program: Val of a before increment()={}".format(a)) # 10
increment() # Function Call
print("In Main Program: Val of a after increment()={}".format(a))  # 11
modifyval()
print("In Main Program: Val of a after modifyval()={}".format(a)) # 22