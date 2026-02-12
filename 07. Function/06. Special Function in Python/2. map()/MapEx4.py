#program for Finding Squares and Square roots for List of Numbers by using map()
#MapEx4.py
print("Enter List of Values separated by comma:")
nums=[float(val) for val in input().split(",") if float(val)>0]
sqrvals=list(map(lambda val:val**2,nums))
sqrtvals=list(map(lambda val:val**0.5,nums))
print("-------------------------------------------")
print("Numbers\t\tSquares\t\tSquare Roots")
print("-------------------------------------------")
for n,sqv,sqrtv in zip(nums,sqrvals,sqrtvals):
    print("\t{}\t\t{}\t\t\t{}".format(n,sqv,round(sqrtv,2)))
print("-------------------------------------------")