#program for Listing the files in Folder
#OSListFileEx1.py
import os
FilesList=os.listdir("C:\\Users\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\06 Working OS Based Operations with File and Folders") # find folder in file counting
print("Number of Files=",len(FilesList))
for FileName in FilesList:
    print("\t{}".format(FileName))