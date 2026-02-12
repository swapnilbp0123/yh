#program for accpepting a Numerical value and decide weather It +ve or -ve or zero
#IfElIFElseStmtEx1.py
value=float(input("Enter any Numerical Value:"))  #0
if(value>0):
    print("\t{} is +VE Value".format(value))
elif(value<0):
    print("\t{} is -VE value".format(value))
else:
    print("\t{} is ZERO".format(value))
print("I am from outer if..else Statement")
