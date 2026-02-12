# Python program to create a list reflecting the run-length encoding from a given list of integers or a given list of characters.
# 	Original list:
# 	[1, 1, 2, 3, 4, 4.3, 5, 1]
# 	List reflecting the run-length encoding from the said list:
# 	[[2, 1], [1, 2], [1, 3], [1, 4], [1, 4.3], [1, 5], [1, 1]]
# 	Original String:
# 	automatically
# 	List reflecting the run-length encoding from the said string:
# 	[[1, 'a'], [1, 'u'], [1, 't'], [1, 'o'], [1, 'm'], [1, 'a'], [1, 't'], [1, 'i'], [1, 'c'], [1, 'a'], [2, 'l'], [1, 'y']]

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
            count = 1
            run_length.append([count,current])
        current = given[i]

if count > 1:
    run_length.append([count, current])
else:
    run_length.append([count,current])
print(run_length)