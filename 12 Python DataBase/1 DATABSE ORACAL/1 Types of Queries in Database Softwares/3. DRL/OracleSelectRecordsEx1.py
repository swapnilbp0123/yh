#Program for Reading the Records from Employee Table
#OracleSelectRecordsEx1.py
import oracledb as orc
def recordselect():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        sq="select * from employee"
        curobj.execute(sq)
        #get the records from cursor object by using fetchone()
        print("-"*50)
        while(True):
            record=curobj.fetchone()
            if record!=None:
                for val in record:
                    print("\t{}".format(val),end="\t")
                print()
            else:
                print("-" * 50)
                break
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
#main p[rogram
recordselect()