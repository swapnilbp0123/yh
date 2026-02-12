#Program for Extracting the names and marks  from given Text
#ExtractNamesMarksEx.py
import re
gd="Rossum of the author of python and whose marks 77 , Travis the author of numpy and whose marks 54 , Kinney is the author of pandas and whose marks 38 and Hunter is the author of matplotlib and whose marks 88"
msp=r"\d+"
nsp="[A-Z][a-z]+"
nameslist=re.findall(nsp,gd)
markslist=re.findall(msp,gd)
print("-"*50)
print("\tNames\tMarks")
print("-"*50)
for names,marks in zip(nameslist,markslist):
    print("\t{}\t{}".format(names,marks))
print("-"*50)