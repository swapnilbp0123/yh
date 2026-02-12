#Program for Calculating Sum of Cubes of First N Natural Numbers
#NatNumsCubesSumEx2.py
n=int(input("Enter How Many Natural numebrs Squares Sum want to Find:"))
if(n<=0):
    print("{} is invalid Input".format(n))
else:
    print("-" * 50)
    print("Natural Numbers\tNat Nums Squares\tNat Nums Cubes")
    s,ss,cs=0,0,0 # Additive Identity
    for i in range(1,n+1):
        print("\t{}\t\t\t\t{}\t\t\t\t{}".format(i,i**2,i**3))
        s=s+i
        ss=ss+i**2
        cs=cs+i**3
    else:
        print("-" * 50)
        print("\t{}\t\t\t\t{}\t\t\t\t{}".format(s,ss,cs))
        print("-" * 50)