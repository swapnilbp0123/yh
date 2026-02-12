#program for accepting Two Integer Values and Swap them
#ArithmeticOpEx6.py
a,b=int(input("Enter first Integer number: ")),int(input("Enter Second Integer number: "))
print("-"*50)
print("\tOriginal Value of a=",a)
print("\tOriginal Value of b=",b)
print("-"*50)
#Swapping Logic--Single Line assignment
a=a*b
b=a//b
a=a//b
print("\tSwapped Value of a=",a)
print("\tSwapped Value of b=",b)
print("-"*50)