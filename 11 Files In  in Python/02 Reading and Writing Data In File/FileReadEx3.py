#program for Accepting any file name and display Its Content
#FileReadEx3.py
FileName=input("Enter Any File Name: ")
with open(FileName,"rt") as fp:
    filedata=fp.read()
    print("-----------------------------------------")
    print(filedata)
    print("-----------------------------------------")