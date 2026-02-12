# Python program to generate a 3*4*6 3D array whose each element is *.

flst = []
for i in range(3):
   ulst = []
   for a in range(4):
       lst = []
       for i in range(6):
           lst.append("*")
       ulst.append(lst)
   flst.append(ulst)