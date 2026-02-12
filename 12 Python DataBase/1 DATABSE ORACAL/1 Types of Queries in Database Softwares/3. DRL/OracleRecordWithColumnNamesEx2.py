#Program for Getting the Column Names along with Records  from any Table
#OracleRecordWithColumnNamesEx.py
import oracledb as orc
def getrecordswithcolnames():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        sq="select * from %s" %input("Enter Any table name:")
        curobj.execute(sq)
        #get Column Names from cursor object by using by pre-defined attribute 'description'
        print("-"*50)
        for colname in [colinfo[0] for colinfo in curobj.description]:
            print("\t{}".format(colname),end="\t")
        print()
        print("-" * 50)
        #Code for Getting the Records
        records=curobj.fetchall()
        if(len(records)==0):
            print("\t\tNo Records Found")
        else:
            for record in records:
                for val in record:
                    print("\t{}".format(val), end="\t")
                print()
        print("-" * 50)
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
#main p[rogram
getrecordswithcolnames()