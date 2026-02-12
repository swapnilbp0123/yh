import oracledb as orc

from Bank_Exception import AcNotFoundError


def view_customer():
    try:
        conobj = orc.connect("system/Tiger@localhost/FREE")
        curobj = conobj.cursor()
        acno = int(input("Enter AC No to View Details: "))

        # Query to fetch customer details
        sq = "SELECT * FROM Banking WHERE ACNO = %d" % acno
        curobj.execute(sq)
        result = curobj.fetchone()
        if result:
            print("*" * 50)
            print("Customer Details:")
            print("ACNO     :", result[0])
            print("NAME     :", result[1])
            print("BALANCE  :", result[2])
            print("PIN      :", result[3])
            print("BANK NAME:", result[4])
            print("*" * 50)
        else:
            raise AcNotFoundError
    except ValueError:
        print("Don't Enter Alphabets or Special Characters for Withdrawal Amount")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
    except AcNotFoundError:
        print("Account Not Found...Try Again...!")

