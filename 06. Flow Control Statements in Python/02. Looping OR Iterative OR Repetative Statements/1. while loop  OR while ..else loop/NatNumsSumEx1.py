#Program for Calculating Sum of First N Natural Numbers
#NatNumsSumEx1.py
n=int(input("Enter How Many Natural numebrs Sum want to Find:"))
if(n<=0):
    print("{} is invalid Input".format(n))
else:
    print("-" * 50)
    print("Natural Numbers within:{}".format(n))
    p=0 # Additive Identity
    i=1
    while(i<=n):
        print("\t{}".format(i))
        p=p+i
        i=i+1
    else:
        print("-" * 50)
        print("Sum={}".format(p))
        print("-" * 50)