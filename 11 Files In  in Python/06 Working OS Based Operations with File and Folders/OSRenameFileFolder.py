#program for Renaming a Folder / File
#OSRenameFileFolder.py
import os
try:
    os.rename(src="C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\06 Working OS Based Operations with File and Folders\\student.json",dst="C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\06 Working OS Based Operations with File and Folders\\techer.json") # file path madhe pahije  nahi tar File Name  Not Found
    print("Folder / File Renamed--veryiy") # Path file taka renance karaych  nahi tar File Name  Not Found dakhavate
except FileNotFoundError:
    print("Source Folder / File Name  Not Found")