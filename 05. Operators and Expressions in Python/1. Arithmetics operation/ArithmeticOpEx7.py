#program for accepting Two Integer Values and Swap them
#ArithmeticOpEx7.py
a,b=int(input("Enter first Integer number: ")),int(input("Enter Second Integer number: "))
print("-"*50)
print("\tOriginal Value of a=",a)
print("\tOriginal Value of b=",b)
print("-"*50)
#Swapping Logic--Single Line assignment
a=a^b # Bitwise XOR
b=a^b # Bitwise XOR
a=a^b # Bitwise XOR
print("\tSwapped Value of a=",a)
print("\tSwapped Value of b=",b)
print("-"*50)