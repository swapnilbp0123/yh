#Program for accepting List of Values and filter only Primes
#FilterEx6.py
def isPrime(n): # Normal Function
    if(n>=2):
        res=True
        for i in range(2,n):
            if n%i==0:
                res=False
                break
        return res
    else:
        return False

#main program
print("Enter list of Numerical integer Values separated by comma:")
values=[int(val) for val in input().split(",")]
print("List of Values=",values)
primeslist=list(filter(isPrime, values))
print("List of Prime number=",primeslist)