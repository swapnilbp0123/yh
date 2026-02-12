import oracledb as orc

from Bank_Exception import AcNotFoundError


def search_cust():
    try:
        conobj=orc.connect("system/Tiger@localhost/FREE")
        curobj=conobj.cursor()
        acno = int(input("Enter AC No for Search : "))

        sq=" select * from Banking where ACNO = %d" % acno
        curobj.execute(sq)
        result=curobj.fetchone()
        if result:
            print("*" * 50)
            print("Account Number Exist in Bank...")
            print("*"*50)
        else:
            raise AcNotFoundError
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
    except AcNotFoundError:
        print("Account Not Found...Try Again...!")