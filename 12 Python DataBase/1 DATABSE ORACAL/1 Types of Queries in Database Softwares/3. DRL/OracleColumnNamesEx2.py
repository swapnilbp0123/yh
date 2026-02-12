#Program for Getting the Column Names from any Table
#OracleColumnNamesEx2.py
import oracledb as orc
def getcolnames():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        sq="select * from employee"
        curobj.execute(sq)
        #get Column Names from cursor object by using by pre-defined attribute 'description'
        print("-"*50)
        for colname in [colinfo[0] for colinfo in curobj.description]:
            print("\t{}".format(colname),end="\t")
        print()
        print("-" * 50)
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
#main p[rogram
getcolnames()
