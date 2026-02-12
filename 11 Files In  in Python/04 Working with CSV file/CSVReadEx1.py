#Program for Reading the CSV File Data by using TextIOWrapper Class Object
#CSVReadEx1.py
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\04 Working with CSV file\\employee.csv","r") as fp:
    csvfiledata=fp.read()
    print(csvfiledata)