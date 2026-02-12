#Program for Reading the Data from CSV File by using DictReader() of csv module
#CSVReadEx3.py
import csv
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\04 Working with CSV file\\employee.csv","r") as fp:
    print("-----------------------------------------------")
    csvdr=csv.DictReader(fp) # here csvr is an object of <class, csv.DictReader>
    for record in csvdr:
       for hn,hv in record.items():
           print("\t{}--->{}".format(hn,hv))
       print("-----------------------------------------------")