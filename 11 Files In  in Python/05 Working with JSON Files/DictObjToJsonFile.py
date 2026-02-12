#Program for Saving OR transfering Dict Object data into JSON File.
#DictObjToJsonFile.py
import json  #os and json pre defined module ahe dusar module khetal tar modul not found manate
dictobj={'sno': 100, 'name': 'Rossum', 'marks': 56.78}
print("---------------------------------------------------------------------")
print("Dict Object Data=",dictobj)
print("Type of dictobj=",type(dictobj))
print("---------------------------------------------------------------------")
# Save Dict Object data into JSON JSON File by using dump() of json module
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\05 Working with JSON Files\\student.json","w") as fp: #path jete ahe tethe studen data file cha data save hote
	json.dump(dictobj,fp)
	print("Dict Object Data Saved in Json File--verify")