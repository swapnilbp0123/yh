#program for Removing a File
#OSRemoveFile.py
import os
try:
    os.remove("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\06 Working OS Based Operations with File and Folders\\Swapnil\\OSFolderCreate.py") # OSFolderCreate remove kel ahe swapnil folder madhun
    print("File Deleted")
except FileNotFoundError:
    print("File Does not Exist")