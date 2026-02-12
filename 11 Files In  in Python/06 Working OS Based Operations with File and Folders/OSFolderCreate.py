#program for Creating a folder
#OSFolderCreate.py
import os #os and json pre defined module ahe dusar module khetal tar modul not found manate
try:
    os.mkdir("KVR") # new kvr folder crete kel ahe 
    print("Folder Created--veryiy")
except FileExistsError:
    print("Folder already exists")
except FileNotFoundError:
    print("Root Folder not found")