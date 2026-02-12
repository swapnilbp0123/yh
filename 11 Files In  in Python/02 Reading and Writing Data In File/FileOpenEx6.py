#program for Opening the file
#FileOpenEx5.py
try:
    fp=open("kvr4.data","x+")
    print("-"*40)
    print("File Opened in Write Mode Successfully")
    print("\tFile Name=",fp.name) # name is Called attribute
    print("\tIs File Closed=",fp.closed) # closed is Called attribute
    print("\tFile Mode=",fp.mode)# mode is Called attribute
    print("\tIs File Writeable=",fp.writable()) # True
    print("\tIs File Readable=",fp.readable()) # True
    print("-"*40)
except FileExistsError:
    print("File Name already exist")