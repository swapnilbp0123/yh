# Python program to shuffle and print a specified list.

import random
lst = [int(val) for val in input("Enter list separated by comma:").split(",")]
print(lst)
random.shuffle(lst)
print(lst)