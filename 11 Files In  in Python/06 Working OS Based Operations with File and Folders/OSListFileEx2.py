#program for Listing the Python files in Folder
#OSListFileEx2.py
import os
FilesList=os.listdir("C:\\Users\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\06 Working OS Based Operations with File and Folders")
print("Number of Files=",len(FilesList)) # find folder in file counting 
nop=0
for FileName in FilesList:
    if(FileName[-3:]==".py"):
        nop+=1
        print("\t{}".format(FileName))
print("Number of Files=",nop)