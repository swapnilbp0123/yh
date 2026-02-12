#Program for Reading the Records from Employee Table
#OracleSelectRecordsEx3.py
import oracledb as orc
def recordselect():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        sq="select * from employee"
        curobj.execute(sq)
        #get the records from cursor object by using fetchall()
        print("-"*50)
        records=curobj.fetchmany()
        for record in records:
            for val in record:
                print("\t{}".format(val), end="\t")
            print()
        print("-" * 50)
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
#main p[rogram
recordselect()