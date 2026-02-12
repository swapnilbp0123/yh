# Python program to check if all items of a given list of strings is equal to a given string.
lst = ["apple", "apple", "apple"]
str = "apple"
decider = True
for i in lst:
    if i != str:
        decider = False
if decider:
    print("True")
else:
    print("False")