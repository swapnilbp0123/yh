#program for Adding Two Numbers By using functions
#ApproachEx1.py
#INPUT      : Taking from Function Call
#PROCESS    : Done in Function Body
#OUTPUT     : Giving Back to Function Call
def addop(a,b):
    c=a+b
    return c

#Main Program
#accept the Values from KBD
k=float(input("Enter First Value:"))
v=float(input("Enter Second Value:"))
r=addop(k,v) # Function Call
print("Sum({},{})={}".format(k,v,r))
print("----------------------------------------")
a=float(input("Enter First Value:"))
b=float(input("Enter Second Value:"))
c=addop(a,b) # Function Call
print("Sum({},{})={}".format(a,b,c))