#program for deciding Whether the given value is Palindrome or not
#AnonymousFunsEx3.py
decide= lambda value: "Palindrome" if value==value[::-1] else "Not Palindrome"
#Main Program
#Accept the Values from Key Board
value=input("Enter Any value:")
res=decide(value)
print("{} is {}".format(value,res))