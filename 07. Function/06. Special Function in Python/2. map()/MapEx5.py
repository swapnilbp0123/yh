#Program for finding Sum of Two List Eleemnts
#MapEx5.py
print("Enter List of Elements for First List Separated by comma:")
lst1=[float(val) for val in input().split(",")]
print("Enter List of Elements for Second List Separated by comma:")
lst2=[float(val) for val in input().split(",")]
#add two List Elements
lst3=list(map(lambda k,v: k+v, lst1,lst2))
print("-------------------------------------------")
print("List1\t\tList2\t\tList3")
print("-------------------------------------------")
for n1,n2,n3 in zip(lst1,lst2,lst3):
    print("\t{}\t{}\t\t{}".format(n1,n2,n3))
print("-------------------------------------------")