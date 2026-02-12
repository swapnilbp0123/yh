# Write a Python program to round every number of a given list of numbers and print the total sum multiplied by the length of the list.
# 	Original list: [22.4, 4.0, -16.22, -9.1, 11.0, -12.22, 14.2, -5.2, 17.5]
# 	Result:
# 	243

sl = [22.4, 4.0, -16.22, -9.1, 11.0, -12.22, 14.2, -5.2, 17.5]
tot = 0
ans = len(sl)
for i in sl:
    tot = tot + round(i)
print (ans*tot)