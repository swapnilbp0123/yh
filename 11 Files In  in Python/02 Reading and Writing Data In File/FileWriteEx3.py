#Program for Writing the data to the file--writelines()
itobj= {10:"Apple",20:"Mango",30:"Kiwi",40:"Sberry"}
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\02 Reading and Writing Data In File\\CollStud.data","a") as fp:
    fp.writelines(str(itobj)+"\n")
    print("Data written to the File")