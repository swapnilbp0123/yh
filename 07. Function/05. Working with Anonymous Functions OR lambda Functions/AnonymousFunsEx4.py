#program for deciding Whether the given value is Prime or Not
#AnonymousFunsEx4.py
def isPrime(n): # Normal Function
    res=True
    for i in range(2,n):
        if n%i==0:
            res=False
            break
    return res

#Anonymous function
prime=lambda k:"Invalid Input" if k<=1 else "Prime" if isPrime(k) else "Not Prime"
#main Program
n=int(input("Enter Any Numerical Integer Value:"))
res=prime(n)
print("{} is {}".format(n,res))