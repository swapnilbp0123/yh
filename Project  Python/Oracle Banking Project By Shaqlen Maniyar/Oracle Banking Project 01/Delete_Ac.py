import oracledb as orc

from Bank_Exception import AcNotFoundError


def Delete_Ac():
    try:
        conobj=orc.connect("system/Tiger@localhost/FREE")
        curobj=conobj.cursor()
        acno = int(input("Enter AC No for Deleting the account: "))
        dq="delete from Banking where ACNO=%d" % acno
        curobj.execute(dq)
        conobj.commit()
        if curobj.rowcount > 0:
            print("*" * 50)
            print("Account Deleted Successfully...!")
            print("*" * 50)
        else:
            raise AcNotFoundError
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
    except AcNotFoundError:
        print("Account Not Found...Try Again...!")