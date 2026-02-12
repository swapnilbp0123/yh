#Program for accepting a +VE Numerical Value and Decide whether It is even or odd
#TernaryOpEx3.py
n=int(input("Enter Any Numerical Value:"))
res="Invalid Input" if n<=0 else  "EVEN" if n%2==0 else "ODD"
print("{} is {}".format(n,res))