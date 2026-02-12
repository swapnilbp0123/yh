#Program for Demonstrating The Need of List Comprehension
#ListCompEx1.py
lst=[10,20,-30,-40,50,-60,0,70,-80]
pslist=[ val     for val in lst   if val>0    ]  # List Comprehension
nslist=[ val     for val in lst   if val<0    ]  # List Comprehension
print("List of Original Values={}".format(lst))
print("List of +Ve Values={}   Type={}".format(pslist,type(pslist)))
print("List of -Ve Values={}   Type={}".format(nslist,type(nslist)))