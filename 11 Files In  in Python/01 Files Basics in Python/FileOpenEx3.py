#program for Opening the file
#FileOpenEx3.py
try:
    with open("kvr1.data","r") as fp:
        print("-"*50)
        print("File Opened Successfully in read Mode")
        print("Type of fp=", type(fp))  # TextIOWrapper
        print("\tIs the File Closed within with open() as =", fp.closed)
        print("-"*50)
    print("*"*50)
    print("\tIs the File Closed after with open() as =", fp.closed)
except FileNotFoundError:
    print("File Does Not Exist")