#program for Generating Mul Table for a Given Number where Number Must be +VE
#WhileLoopEx3.py
n=int(input("Enter a number for generating Mul Table:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("-"*50)
    print("Mul Table for:{}".format(n))
    print("-" * 50)
    i=1
    while(i<11):
        print("\t{} x {} = {}".format(n,i,n*i))
        i=i+1
    else:
        print("-" * 50)