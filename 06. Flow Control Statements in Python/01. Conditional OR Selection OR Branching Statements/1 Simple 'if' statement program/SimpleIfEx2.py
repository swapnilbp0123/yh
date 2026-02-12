#program for calculate simple interest and total amount to pay
# by accepting principle amount,rate of interest and time
#SimpleIfEx2.py

p=float(input("Enter Principle Amount:"))#p=-1000
t=float(input("Enter Time:"))# t=2
r=float(input("Enter Rate of Interest:")) # r=3
if(p>0 and t>0 and r>0): # 1 and 1 and 1 =1
    si=(p*t*r)/100
    totamt=p+si
    print("Simple Interest={}".format(si))
    print('Total Amount={}'.format(totamt))
if(p<=0):
    print("\t{} is Invalid Principle Amount-can't cal si".format(p))
if(t<=0):
    print("\t{} is Invalid Time-can't cal si".format(t))
if(r<=0):
    print("\t{} is Invalid Rate of Interest-can't cal si".format(r))
print("Program Execution Completed")


