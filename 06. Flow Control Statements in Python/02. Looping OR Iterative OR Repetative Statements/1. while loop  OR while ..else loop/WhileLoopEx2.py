#Program for Genertaing N to 1 Values where N is +Ve
#WhileLoopEx2.py
n=int(input("Enter How Many Number u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("-" * 50)
    print("Numbers from {} to 1".format(n))
    print("-" * 50)
    i=n # Initlization Part
    while(i>=1): # Cond Part
        print("\t{}".format(i))
        i=i-1 # Updation Part
    else:
        print("-"*50)
    print("Program exeuction Completed")  