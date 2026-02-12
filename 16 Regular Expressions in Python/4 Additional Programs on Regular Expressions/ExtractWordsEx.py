#Program for Extracting the words from given Text
#ExtractWordsEx.py
import re
gd="Rossum of the author of python , Travis the authof of numpy , Kinney is the author of pandas and Hunter is the author of matplotlib"
sp="[A-Za-z]+"
words=re.findall(sp,gd)
for val in words:
	print(val)