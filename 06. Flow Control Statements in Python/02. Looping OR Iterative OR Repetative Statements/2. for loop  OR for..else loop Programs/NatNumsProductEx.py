#Program for Calculating Product  First N Natural Numbers
#NatNumsProductEx.py
n=int(input("Enter How Many Natural numbers Product want to Find:"))
if(n<=0):
    print("{} is invalid Input".format(n))
else:
    print("-" * 50)
    print("Natural Numbers within:{}".format(n))
    p=1 # Multiplicative Identity
    for i in range(1,n+1):
        print("\t{}".format(i))
        p=p*i
    else:
        print("-" * 50)
        print("product={}".format(p))
        print("-" * 50)