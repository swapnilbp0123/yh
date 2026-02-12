#Program for Getting the Column Names from any Table
#OracleColumnNamesEx.py
import oracledb as orc
def getcolnames():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        sq="select * from student"
        curobj.execute(sq)
        #get Column Names from cursor object by using by pre-defined attribute 'description'
        print("-"*50)
        for colinfo in curobj.description:
            print("\t{}".format(colinfo[0]),end="\t")
        print()
        print("-" * 50)
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
#main p[rogram
getcolnames()