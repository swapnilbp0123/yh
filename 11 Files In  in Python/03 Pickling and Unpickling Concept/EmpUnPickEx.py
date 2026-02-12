#program for Reading the Records from File (emp.pick) by using Un-Pickling Process.
#EmpUnPickEx.py
import pickle
with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\03 Pickling and Unpickling Concept\\emp.pick","rb") as fp:
    print("-"*50)
   
    while(True):
        try:
           record = pickle.load(fp)
           for val in record:
               print("\t{}".format(val),end="\t")
           print()
        except EOFError:
            print("-" * 50)
            break