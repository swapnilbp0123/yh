#program for accpepting Two Numerical value and
#Find Biggest amoung them
#SimpleIfEx4.py
v1=float(input("Enter First Numerical Value:"))
v2=float(input("Enter Second Numerical Value:"))
if(v1>v2):
    print("\tMax({},{})={}".format(v1,v2,v1))
    print("\tMin({},{})={}".format(v1,v2,v2))
if(v2>v1):
    print("\tMax({},{})={}".format(v2,v1,v2))
    print("\tMin({},{})={}".format(v2,v1,v1))
if(v1==v2):
    print("\tBoth Values are equal")


