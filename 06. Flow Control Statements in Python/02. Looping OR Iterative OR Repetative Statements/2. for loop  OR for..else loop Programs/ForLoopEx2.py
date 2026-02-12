#Program for Genertaing N to 1 Values where N is +Ve
#ForLoopEx2.py
n=int(input("Enter How Many Number u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("-" * 50)
    print("Numbers from {} to 1".format(n))
    print("-" * 50)
    for i in range(n,0,-1):
        print("\t{}".format(i))
    else:
        print("-" * 50)