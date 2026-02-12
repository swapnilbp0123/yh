#PROGRAM FOr Generating Mult Tables from 1 to N where N is +ve
#InnerloopEx5.py
n=int(input("Enter How Many mul Tables u want:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    for num in range(1,n+1): # Outer loop Supply the Numbers
        print("-"*50)
        print("Mul Table for:{}".format(num))
        print("-" * 50)
        for i in range(1,11): # inner loop--generates Mul Table for outer loop suuplied Number
            print("\t{} x {} = {}".format(num,i,num*i))
        else:
            print("-" * 50)