#program for Generating Mul Table for a Given Number where Number Must be +VE
#FoorLoopEx3.py
n=int(input("Enter a number for generating Mul Table:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("-"*50)
    print("Mul Table for:{}".format(n))
    print("-" * 50)
    for i in range(1,11):
        print("\t{} x {} = {}".format(n,i,n*i))
    else:
        print("-" * 50)