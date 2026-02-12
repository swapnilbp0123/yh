#   Write a Python program to find the list with maximum and minimum length.
# 	Original list:
# 	[[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]]
# 	List with maximum length of lists:
# 	(3, [13, 15, 17])
# 	List with minimum length of lists:
# 	(1, [0])
# 	Original list:
# 	[[0], [1, 3], [5, 7], [9, 11], [3, 5, 7]]
# 	List with maximum length of lists:
# 	(3, [3, 5, 7])
# 	List with minimum length of lists:
# 	(1, [0])
# 	Original list:
# 	[[12], [1, 3], [1, 34, 5, 7], [9, 11], [3, 5, 7]]
# 	List with maximum length of lists:
# 	(4, [1, 34, 5, 7])
# 	List with minimum length of lists:
# 	(1, [12])

sl = [[0], [1], [1, 3], [5, 7], [9, 11], [13, 15, 17]]
print(sl)
ml= len(sl[1])
for i in sl:
    if len(i) < ml:
        ml = len(i)
mal = len(sl[1])
for i in sl:
    if len(i) > mal:
        mal = len(i)
for i in sl:
    if len(i) == ml:
        print(f"Minimum length is {ml} with element",i)
    elif len(i) == mal:
        print(f"Minimum length is {mal} with element",i)
    else: pass