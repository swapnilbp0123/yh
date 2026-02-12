#program for Reading the Data from File
#FileReadEx2.py
try:
    with open("student.data","r") as fp:
        filedata=fp.readlines()
        for value in filedata:
            print(value,end="")
except FileNotFoundError:
    print("File Does not Exist")