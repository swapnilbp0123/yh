#Program for Converting Dict Object data into JSON String format.
#DictObjToJsonStrData.py
dictobj={'sno': 100, 'name': 'Rossum', 'marks': 56.78}
print("---------------------------------------------------------------------")
print("Dict Object Data=",dictobj)
print("Type of dictobj=",type(dictobj))
print("---------------------------------------------------------------------")
#Converting Dict Object data into JSON String format by using str()
jsonstrdata=str(dictobj)
print("Json String Data=",jsonstrdata)
print("Type of jsonstrdata=",type(jsonstrdata))
print("---------------------------------------------------------------------")