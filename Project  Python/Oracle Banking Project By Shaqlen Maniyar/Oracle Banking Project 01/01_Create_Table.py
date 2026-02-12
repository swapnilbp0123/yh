import oracledb as orc
def tablecreate():
    try:
        conobj=orc.connect("system/Tiger@localhost/FREE")
        curobj=conobj.cursor()
        tq="create table Banking (ACNO number(4) primary key,CNAME varchar2(10) not null,BALANCE number(10,2) not null,PIN number(4)not null,BNAME varchar(10) not null)"
        curobj.execute(tq)
        print("Table created successfully-verify ")
        print("NOW TO MAIN PROGRAM...")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

tablecreate()