#Program for Demonstrating The Need of Set Comprehension
#SetCompEx1.py
lst=[10,20,-30,-40,50,-60,0,70,-80]
pslist={ val     for val in lst   if val>0    }  # set Comprehension
nslist={ val     for val in lst   if val<0   } # set Comprehension
print("List of Original Values={}".format(lst))
print("List of +Ve Values={}   Type={}".format(pslist,type(pslist)))
print("List of -Ve Values={}   Type={}".format(nslist,type(nslist)))