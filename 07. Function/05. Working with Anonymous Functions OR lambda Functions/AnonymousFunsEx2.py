#program for Finding Biggest of Two Numbers by using Anonymous functions
#AnonymousFunsEx2.py
findbig=lambda k,v: k if k>v else v if v>k else "Both Values are Equal"    # Anonymous functions

#Main Program
#Accept the Values from Key Board
a=float(input("Enter first number: "))
b=float(input("Enter second number: "))
res=findbig(a,b)
print("Max({},{})={}".format(a,b,res))