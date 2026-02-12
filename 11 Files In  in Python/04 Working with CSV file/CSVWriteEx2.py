#programm for Creating CSV File and Writing the Dict of Records to the csv file
#CSVWriteEx2.py
import csv # Step-1
colnames=["PID","PNAME","PRICE"] # Step-2
records=[{"PID":100,"PNAME":"KitKat","PRICE":20},
        {"PID":200,"PNAME":"Cadburry","PRICE":40},
        {"PID":300,"PNAME":"MangoByte","PRICE":5},
        {"PID":400,"PNAME":"ChacoPie","PRICE":30}] # Step-3
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\04 Working with CSV file\\product.csv","w") as fp: #Step-4
    csvdwr=csv.DictWriter(fp,fieldnames=colnames) # Step-5
    #Here csvdwr is an object <class, csv.DictWriter>
    #here csvdwr contains Two Functions 1. writeheader() 2. writerows()
    csvdwr.writeheader() #Step-6
    csvdwr.writerows(records) #Step-7
    print("CSV File Created --verify")
