#Program for Reading OR transfering JSON File data into Dict Object.
#JsonFileToDictObj.py
import json
try:
	with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\05 Working with JSON Files\\student.json","r") as fp: # student data file asel tar dakhavate nahi tar file dakhavat nahi
		dictobj=json.load(fp)
		print("---------------------------------------------------------------------")
		print("Dict Object Data=",dictobj)
		print("Type of dictobj=",type(dictobj))
		print("---------------------------------------------------------------------")
		for k,v in dictobj.items():
			print("\t{}---->{}".format(k,v))
except FileNotFoundError:
	print("Json File Does not Exist")