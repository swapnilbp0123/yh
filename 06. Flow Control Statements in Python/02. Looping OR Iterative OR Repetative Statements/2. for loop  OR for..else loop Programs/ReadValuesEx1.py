#program for reading Values from key baord and display
#ReadValuesEx1.py
n=input("Enter How Many Values u have:")
if(n.isdigit()):
    n=int(n)
    if(n<=0):
        print("\t{} is Invalid Input".format(n))
    else:
        lst=[] # empty list for placing the values
        for i in range(1,n+1):
            value=float(input("Enter {} Value:".format(i)))
            lst.append(value)
        else:
            print("List of Values:")
            print(lst)
else:
    print("Don't enter alnums,strs and symbols")