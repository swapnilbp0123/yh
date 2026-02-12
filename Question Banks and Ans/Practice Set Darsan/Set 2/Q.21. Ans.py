# Python program to convert a list of characters into a string.
import functools
lst = ["a", "p", "p", "l", "e", " ", "i", "s", " ", "s", "w", "e", "e", "t"]
print(lst)
s = ""
s = s.join(lst)
print(s)

lst = list(map(str,input("Enter the list of words separated by comma: ").split(",")))
print(lst)
string = functools.reduce(lambda x, y: x + " " + y, lst)
print(string)