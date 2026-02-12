#Program for Calculating Sum of Squares of First N Natural Numbers
#NatNumsSquaresSumEx1.py
n=int(input("Enter How Many Natural numebrs Squares Sum want to Find:"))
if(n<=0):
    print("{} is invalid Input".format(n))
else:
    print("-" * 50)
    print("Natural Numbers\tNat Nums Squares")
    s=0 # Additive Identity
    ss=0# Additive Identity
    i=1
    while(i<=n):
        print("\t{}\t\t\t\t{}".format(i,i**2))
        s=s+i
        ss=ss+i**2
        i=i+1
    else:
        print("-" * 50)
        print("\t{}\t\t\t\t{}".format(s,ss))
        print("-" * 50)