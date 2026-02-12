#Python program to find N largest elements from a list

n = int(input("Which Largest number You Need :"))
lst = [192,345,53,2,1,4,543,55,2,23,42,21,443,3342]
lst.sort()
print(lst[-n])