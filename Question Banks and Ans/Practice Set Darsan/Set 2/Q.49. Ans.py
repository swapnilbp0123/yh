# Write a Python program to convert list to list of dictionaries.
# Sample lists: ["Black", "Red", "Maroon", "Yellow"], ["#000000", "#FF0000", "#800000", "#FFFF00"]
# Expected Output: [{'color_name': 'Black', 'color_code': '#000000'}, {'color_name': 'Red', 'color_code': '#FF0000'}, {'color_name': 'Maroon', 'color_code': '#800000'}, {'color_name': 'Yellow', 'color_code': '#FFFF00'}]

cl = ["Black", "Red", "Maroon", "Yellow"]
nl = ["#000000", "#FF0000", "#800000", "#FFFF00"]

op = []
i = 0
while i < len(cl):
    flst = {}
    flst["color_name"] = cl[i]
    flst["color_code"] = nl[i]
    op.append(flst)
    i += 1
print(op)

print("-"*200)

cl = ["Black", "Red", "Maroon", "Yellow"]
nl = ["#000000", "#FF0000", "#800000", "#FFFF00"]
op = []
for i in range (0,len(cl)):
    flst = {}
    flst["color_name"] = cl[i]
    flst["color_code"] = nl[i]
    op.append(flst)
print(op)