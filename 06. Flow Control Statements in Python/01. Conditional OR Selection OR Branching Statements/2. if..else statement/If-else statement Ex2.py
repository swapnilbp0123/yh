#program for accpepting a Numerical value and decide weather It +ve or -ve or zero
#IfElseStmtEx2.py
value=float(input("Enter any Numerical Value:"))
if(value>0):
    print("\t{} is +VE Value".format(value))
else:
    if(value<0):
        print("\t{} is -VE value".format(value))
    else:
        print("\t{} is ZERO".format(value))
    print("I am from Inner if..else Statement")
print("I am from outer if..else Statement")
