# Python program to print a specified list after removing the 0th, 4th and 5th elements.
#	Sample List : ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
#	Expected Output : ['Green', 'White', 'Black']
Sample_List = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
lst = []
i = 0
while i < len(Sample_List):
    if i == 0 or i == 4 or i == 5:
        i = i + 1
        pass
    else:
        lst.append(Sample_List[i])
        i += 1
print(lst)