#   Python program to create a list reflecting the modified run-length encoding
#   from a given list of integers or a given list of characters.
# 	Original list:
# 	[1, 1, 2, 3, 4, 4, 5, 1]
# 	List reflecting the modified run-length encoding from the said list:
# 	[[2, 1], 2, 3, [2, 4], 5, 1]
# 	Original String:
# 	aabcddddadnss
# 	List reflecting the modified run-length encoding from the said string:
# 	[[2, 'a'], 'b', 'c', [4, 'd'], 'a', 'd', 'n', [2, 's']]

given = [1, 1, 2, 3, 4, 4, 4, 8, 8, 8, 4, 5, 1]
run_length = []
count = 1
current = given[0]
for i in range(1, len(given)):
    if given[i] == current:
        count += 1
    else:
        if count > 1:
            run_length.append([count, current])
        else:
            run_length.append(current)
        current = given[i]
        count = 1
if count > 1:
    run_length.append([count, current])
else:
    run_length.append(current)
print(run_length)

# ------------------------------------------------------
# GPT 
from itertools import groupby
given = [1, 1, 2, 3, 4, 4, 4, 8, 8, 8, 4, 5, 1]
run_length = [[len(list(g)), k] if len(list(g)) > 1 else k for k, g in groupby(given)]
print(run_length)