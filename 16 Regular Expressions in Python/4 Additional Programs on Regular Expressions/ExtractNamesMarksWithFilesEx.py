#Program for Extracting the names and marks  from given Text where It is Present in File (students.info)
#ExtractNamesMarksWithFilesEx.py
import re
try:
    with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\16 Regular Expressions in Python\\4 Additional Programs on Regular Expressions\\students.info","r") as fp:
        filedata=fp.read()
        msp=r"\d+"
        nsp="[A-Z][a-z]+"
        nameslist=re.findall(nsp,filedata)
        markslist=re.findall(msp,filedata)
        print("-"*50)
        print("\tNames\tMarks")
        print("-"*50)
        for names,marks in zip(nameslist,markslist):
            print("\t{}\t{}".format(names,marks))
        print("-"*50)
except FileNotFoundError:
    print("File does not exist")
