#Program for Converting JSON String Data into Dict Object
#JSONStrDataToDictObj.py
import json
print("---------------------------------------------------------------------")
jsonstrdata='{"sno":"100","name":"Rossum","marks":"56.78"}'
print("Json String Data=",jsonstrdata)
print("Type of jsonstrdata=",type(jsonstrdata))
print("---------------------------------------------------------------------")
#Converting JSON String Data into Dict Object by using loads() of json module
dictobj=json.loads(jsonstrdata)
print("Dict Object Data=",dictobj)
print("Type of dictobj=",type(dictobj))
for k,v in dictobj.items():
	print("\t{}---->{}".format(k,v))
print("---------------------------------------------------------------------")