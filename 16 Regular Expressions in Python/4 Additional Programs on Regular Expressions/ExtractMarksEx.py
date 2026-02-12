#Program for Extracting the marks  from given Text
#ExtractMarksEx.py
import re
gd="Rossum of the author of python and whose marks 77 , Travis the author of numpy and whose marks 54 , Kinney is the author of pandas and whose marks 38 and Hunter is the author of matplotlib and whose marks 88"
sp=r"\d+"
markslist=re.findall(sp,gd)
print("List of Marks")
for marks in markslist:
    print("\t{}".format(marks))