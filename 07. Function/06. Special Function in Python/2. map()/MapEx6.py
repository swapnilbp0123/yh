#Program for finding Sum of Two List Eleemnts
#MapEx6.py
print("Enter List of Elements for First List Separated by comma:")
lst1=list(map(float,input().split(","))) #lst1=[500,200,400,2000,3000,4000,5000]
print("Enter List of Elements for Second List Separated by comma:")
lst2=list(map(float,input().split(","))) #lst2=[100,150,100]
if(len(lst1)>len(lst2)):
    for i in range(len(lst1)-len(lst2)):
        lst2.append(0.0)
elif(len(lst2)>len(lst1)):
    for i in range(len(lst2)-len(lst1)):
        lst1.append(0.0)
#add the Lists
lst3=list(map(lambda k,v: k+v, lst1,lst2))
print("-------------------------------------------")
print("List1\t\tList2\t\tList3")
print("-------------------------------------------")
for n1,n2,n3 in zip(lst1,lst2,lst3):
    print("\t{}\t{}\t\t{}".format(n1,n2,n3))
print("-------------------------------------------")

