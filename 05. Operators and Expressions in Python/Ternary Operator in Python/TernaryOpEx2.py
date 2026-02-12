#Program for accepting a Numerical Value and Decide whether It is +ve or -ve or zero
#TernaryOpEx2.py
n=float(input("Enter Any Numerical Value:")) # n=0
res="+VE" if n>0 else "-VE" if n<0 else "ZERO"
print("{} is {}".format(n,res))