#Program for Demonstrating The Need of Dict Comprehension
#DictCompEx1.py
lst=[10,13,14,17,18,23,21,24]
#get Squares for Even numbers 
sqreven={ val:val**2    for val in lst   if val%2==0  }
#get Cubes  for odd numbers 
cubeodd={ val:val**3    for val in lst   if val%2!=0  }
print("-"*50)
print("List of Values={}".format(lst))
print("List of Even Numbers and their Squares")
for en,sqr in sqreven.items():
	print("\t{}-->{}".format(en,sqr))
print("List of Odd Numbers and their Squares")
for on,cub in cubeodd.items():
	print("\t{}-->{}".format(on,cub))
print("-"*50)

