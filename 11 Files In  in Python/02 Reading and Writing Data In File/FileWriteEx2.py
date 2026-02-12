#Program for Reading the student from Key Board and Writes the Data to the file
#FileWriteEx2.py
while(True):
    print("----------------------------------------")
    sno=int(input("Enter Student Number:"))
    sname=input("Enter Student Name:")
    marks=float(input("Enter Student Marks:"))  #here sno,sname,marks are called Objects resides in Main Memory
    with open("student.data","a") as fp:
        fp.write(str(sno)+"\t")
        fp.write(sname+"\t")
        fp.write(str(marks)+"\n")
        print("Data Written to the File")
        print("----------------------------------------")
        ch=input("Do u want insert One More Record(yes/no):")
        if(ch.lower()=="no"):
            print("Thx for using program")
            break
