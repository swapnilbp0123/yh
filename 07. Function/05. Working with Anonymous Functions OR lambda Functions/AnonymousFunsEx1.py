#program for adding Two Numbers by using Anonymous functions
#AnonymousFunsEx1.py
sumop=lambda k,v:k+v  # Anonymous functions

#Main Program
print("Type of sumop=",type(sumop)) # Type of sumop= <class 'function'>
#Accept the Values from Key Board
a=float(input("Enter first number: "))
b=float(input("Enter second number: "))
res=sumop(a,b)
print("Sum({},{})={}".format(a,b,res))