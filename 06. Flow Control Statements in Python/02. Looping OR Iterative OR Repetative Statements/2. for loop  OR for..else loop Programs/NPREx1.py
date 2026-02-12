#program for cal NPR Formula:  n!/(n-r)
#NPREx1.py
n=int(input("Enter Val of N for cal cal npr Formula:"))
r=int(input("Enter Val of R for cal cal npr Formula:"))
if(n<0):
    print("{} is invalid Input".format(n))
if(r<0):
    print("{} is invalid Input".format(r))
else:
    if(n>0) and (r>0):
        fact=1
        for i in range(1,n+1):
            fact=fact*i
        else:
            print("{} P {}={}".format(n,r,fact/(n-r)))