#program for cal simple interest and total amount to pay
# by accepting principle amount,rate of interest and time
#IfElseStmtEx3.py
p=float(input("Enter Principle Amount:"))#p=-1000
t=float(input("Enter Time:"))# t=2
r=float(input("Enter Rate of Interest:")) # r=3
if(p>0 and t>0 and r>0):
    si=(p*t*r)/100
    totamt=p+si
    print("Simple Interest={}".format(si))
    print('Total Amount={}'.format(totamt))
else:
    if (p <= 0):
        print("\t{} is Invalid Principle Amount-cant cal si".format(p))
    if (t <= 0):
        print("\t{} is Invalid Time-cant cal si".format(t))
    if (r <= 0):
        print("\t{} is Invalid Rate of Interest-cant cal si".format(r))