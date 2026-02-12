#Program for demonstrating the need of 'global' keyword
#GlobalKwdEx2.py
def increment():
	global a,b
	a=a+1
	b=b+1
def modifyval():
	global a,b
	a=a*2
	b=b*2
def  accessvals():
	#Here we need not write 'global' keyword bcoz we are Just accessing global variables but not modifying
	c=a+10
	d=b+10
	print("\t Local Variable c={}".format(c))
	print("\t Local Variable d={}".format(d))

#Main Program
a,b=10,20 # Here 'a'  and 'b' are called Global Variable
print("In Main Program: before Increment()  a={}  b={}".format(a,b)) # a=10 b=20
increment() # Function Call
print("In Main Program: After Increment()  a={}  b={}".format(a,b)) # a=11 b=21
modifyval() # Function Call
print("In Main Program: after modifyval() a={}  b={}".format(a,b)) # a=22 b=42
accessvals() # Function Call
print("In Main Program: after accessvals() a={}  b={}".format(a,b)) # a=22 b=42