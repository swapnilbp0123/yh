#Program for Writing the data to the file
#FileWriteEx1.py
sno=300
sname="Hunter"
marks=64.56  #here sno,sname,marks are called Objects resides in Main Memory
with open("student.data","a") as fp:
    fp.write(str(sno)+"\t")
    fp.write(sname+"\t")
    fp.write(str(marks)+"\n")
    print("Data Written to the File")