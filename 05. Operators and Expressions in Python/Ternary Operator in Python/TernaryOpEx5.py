#Program for accepting a Three Numerical Value find biggest among them and check for equality
#TernaryOpEx5.py
a=float(input("Enter First Value:"))
b=float(input("Enter Second Value:"))
c=float(input("Enter Third Value:"))
bv=a if a>=b and a>c else b if b>a and b>=c else c if c>=a and c>b else "All Values are Equal"
print("Max({},{},{})={}".format(a,b,c,bv))
