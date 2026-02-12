#programm for Creating CSV File and Writing the List of Records to the csv file
#CSVWriteEx1.py
import csv # Step-1
colnames=["TNO","TNAME","SUBJECT"] # Step-2
records=[[100,"Rossum","PYTHON"],
        [200,"Travis","Numpy"],
        [300,"Hunter","Matplotlib"],
        [400,"Kinney","Pandas"],
        [500,"Dennis","C"],
        [600,"James","JAVA"] ] # Step-3
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\04 Working with CSV file\\teacher.csv","w") as fp: #Step-4
    csvwr=csv.writer(fp) #Step-5
    #csvwr is an object <class,csv.writer>
    #csvwr object contains Two Function. 1. writerow()  2. writerows()
    csvwr.writerow(colnames) #Step-6
    csvwr.writerows(records) #Step-7
    print("CSV File Created --verify")

