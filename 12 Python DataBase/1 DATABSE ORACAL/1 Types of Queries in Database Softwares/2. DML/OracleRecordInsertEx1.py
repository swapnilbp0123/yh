#program for Reading the Details of Emp and Insert them as Record in employee table
#OracleRecordInsertEx1.py
import oracledb as orc
def recordinsert():
    try:
        conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=conobj.cursor()#Step-3
        #Step-4
        iq="insert into employee values(400,'KVR',0.0,'NIT')"
        curobj.execute(iq)#Step-4
        conobj.commit()
        print("Employee Record Inserted")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

#main p[rogram
recordinsert()