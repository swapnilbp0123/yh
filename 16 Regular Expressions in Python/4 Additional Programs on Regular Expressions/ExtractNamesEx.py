#Program for Extracting the Names  from given Text
#ExtractNamesEx.py
import re
gd="Rossum of the author of python , Travis the authof of numpy , Kinney is the author of pandas and Hunter is the author of matplotlib"
sp="[A-Z][a-z]+"
nameslist=re.findall(sp,gd)
print("List of Names")
for val in nameslist:
    print("\t{}".format(val))