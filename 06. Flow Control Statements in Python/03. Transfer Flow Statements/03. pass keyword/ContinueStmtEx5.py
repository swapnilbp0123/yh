#program for accepting List of Numerical Values and extaract only +VE Values
#ContinueStmtEx5.py
n=int(input("Enter How Many Numerical values u have:"))
if(n<=0):
    print("\t{} is Invalid input".format(n))
else:
    lst=[]
    for i in range(1,n+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        print("List of Values")
        print(lst)
        #Logic for getting +ve Values
        pslist=[]
        for val in lst:
            if(val<=0):
                continue
            pslist.append(val)
        else:
            print("List of +VE Values")
            print(pslist)
            #Code for getting -ve Values
            nslist=list()
            for val in lst:
                if (val>=0):pass
                else:
                    nslist.append(val)
            else:
                print("List of -VE Values")
                print(nslist)
