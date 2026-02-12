#program for Adding Two Numbers By using functions
#ApproachEx3.py
#INPUT      : Taking Input From Function Call
#PROCESS    : Done in Function Body
#OUTPUT     : Displying in Function Body
def addop(k,v):
    r=k+v
    print("Sum({},{})={}".format(k,v,r))

#Main Program
k=float(input("Enter First Value:"))
v=float(input("Enter Second Value:"))
addop(k,v) # Function Call
