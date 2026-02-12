#PROGRAM FOr Generating Mult Tables From one Number to another Number
#InnerloopEx6.py
fromN=int(input("Enter from where u want Mul Tables:"))#4
whereN=int(input("Enter Upto where u want Mul Tables:"))#10
if(fromN>0) and (whereN>0):
    if(fromN<whereN):
        for num in range(fromN,whereN+1):
            print("Mul table for {}".format(num))
            for i in range(1, 11):
                print("\t{} x {} = {}".format(num, i, num * i))
    elif(fromN>whereN):
        for num in range(fromN,whereN-1,-1):
            print("Mul table for {}".format(num))
            for i in range(1, 11):
                print("\t{} x {} = {}".format(num, i, num * i))
    else:
        num=fromN
        print("Mul table for {}".format(num))
        for i in range(1,11): # inner loop--generates Mul Table for outer loop suuplied Number
            print("\t{} x {} = {}".format(num,i,num*i))

else:
    print("Invalid Input")
