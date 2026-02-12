#Program for accepting a Three Numerical Value find biggest among them and check for equality
#TernaryOpEx6.py
a=float(input("Enter First Value:"))
b=float(input("Enter Second Value:"))
c=float(input("Enter Third Value:"))
bv=a if b<=a>c else b if c<=b>a else c if a<=c>b else "All Values are Equal"
print("Max({},{},{})={}".format(a,b,c,bv))
