#program for Opening the file
#FileOpenEx1.py
try:
    kvr=open("kvr1.data","r")
except FileNotFoundError:
    print("File Does Not Exist")
else:
    print("File Opened Successfully in read Mode")
    print("Type of kvr=", type(kvr)) # TextIOWrapper
finally:
    print("i am from finally Block")
    try:
        print("\tIs the File Closed=",kvr.closed)
        kvr.close() # Manual Closing
    except NameError:
        print("\tFile Name Not all Exist and No Need Close")
    else:
        print("\tIs the File Closed=", kvr.closed)