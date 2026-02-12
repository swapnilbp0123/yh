#program for accepting a  number and decide weather It is Prime or not
#BreakStmtEx6.py
n=int(input("Enter any Number:"))
if(n<=1):
    print("\t{} is invalid input".format(n))
else:
    res=True
    for i in range(2,n):
        if(n%i==0):
           res=False
           break

    res="PRIME" if res else "NOT PRIME"
    print("\t{} is {}".format(n,res))