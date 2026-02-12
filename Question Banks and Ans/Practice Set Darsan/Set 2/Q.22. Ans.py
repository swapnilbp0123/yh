# Python program to find the index of an item in a specified list.

random_list = ['a', 'X', '3', '#', 'm', 'Z', '7', '@', 'b', 'Q']
print(random_list)

s = input("Enter what character index you want: ")
if s in random_list:
    print(random_list.index(s))
else:
    print("Item's Not In List")