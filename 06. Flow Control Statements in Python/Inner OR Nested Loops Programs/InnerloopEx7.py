#program for Listing the Primes within the Range
#InnerloopEx7.py
n=int(input("Enter the Range in which we want to display Primes:"))
if(n<=1):
    print("No Prime Numbers with that range")
else:
    print("List of primes within:{}".format(n))
    for num in range(2,n+1): # # Outer loop Supply the Numbers
        res=True
        for i in range(2,num):
            if num%i==0:
                res=False
                break
        if(res):
            print("\t{}".format(num))