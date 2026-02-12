#Program for Genertaing 1 to N Values where N is +Ve
#WhileLoopEx1.py
n=int(input("Enter How Many Number u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("-" * 50)
    print("Numbers within:{}".format(n))
    print("-" * 50)
    i=1 # Initlization Part
    while(i<=n): # Cond Part
        print("\t{}".format(i))
        i=i+1 # Updation Part
    else:
        print("-"*50)
    print("Program exeuction Completed")