#program for Deleting a Folder
#OSFolderDelete.py
import os
try:
    os.rmdir("KVR") # new kvr folder crete kelela delete kel ahe 
    print("Folder Deleted-verify") #folder nasel tar Folder does not exist manate 
except FileNotFoundError:
    print("Folder does not exist")
except OSError:
    print("Ensure that Folder Must be empty")