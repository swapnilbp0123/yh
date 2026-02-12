import oracledb as orc
def Viewall():
    try:
        conobj=orc.connect("system/Tiger@localhost/FREE")
        curobj=conobj.cursor()
        sq="select * from Banking"
        curobj.execute(sq)
        print("-"*70)
        for colname in [colinfo[0] for colinfo in curobj.description]:
            print("{}".format(colname),end="\t\t")
        print()
        print("-" * 70)
        for record in curobj.fetchall():
            for val in record:
                print("{}".format(val), end="\t\t")
            print()
        print("-" * 70)
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
