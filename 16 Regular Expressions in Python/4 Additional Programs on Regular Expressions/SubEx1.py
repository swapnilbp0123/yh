#SubEx1.py
import re
gd="PYTHON"
print("Given Data",gd)
sd1=re.sub("P","J",gd)
print("Resultant data=",sd1)
gd="MISSISSIPPI"
print("Given Data",gd)
sd1=re.sub("I","K",gd)
print("Resultant data=",sd1)
gd="Hyd is the cap of TS"
sd1=re.sub(r"\s","->",gd)
print("Resultant data=",sd1)
sd2=re.sub("->","<->",sd1)
print("Resultant data=",sd2)