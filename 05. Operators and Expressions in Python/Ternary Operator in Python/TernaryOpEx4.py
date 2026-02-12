#Program for accepting a Two Numerical Value find biggest among them and check for equality
#TernaryOpEx4.py
a=float(input("Enter First Value:")) # 10
b=float(input("Enter Second Value:")) # 10
bv= a  if a>b else b if b>a else "Both Values are Equal"
print("Max({},{})={}".format(a,b,bv))