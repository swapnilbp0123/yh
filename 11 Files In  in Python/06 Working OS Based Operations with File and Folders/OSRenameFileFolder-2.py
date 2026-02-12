#program for Renaming a Folder / File
#OSRenameFileFolder.py
import os
try:
    os.rename("student.json","teacher-2.json") # pycharm madhe run kara vscode only run path

    print("Folder / File Renamed--veryiy")
except FileNotFoundError:
    print("Source Folder / File Name  Not Found")

