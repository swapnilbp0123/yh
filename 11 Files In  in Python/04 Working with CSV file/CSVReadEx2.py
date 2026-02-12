#Program for Reading the Data from CSV File by using reader() of csv module
#CSVReadEx2.py
import csv
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\04 Working with CSV file\\employee.csv","r") as fp:
    print("-----------------------------------------------")
    csvr=csv.reader(fp) # here csvr is an object of <class, _csv.reader>
    for record in csvr: # here record is an object of <class, list>
        for val in record:
            print("\t{}".format(val),end="\t")
        print()
    print("-----------------------------------------------")