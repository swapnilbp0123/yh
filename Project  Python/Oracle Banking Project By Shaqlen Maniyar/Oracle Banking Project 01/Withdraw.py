import oracledb as orc

from Bank_Exception import NegativeValueError, AcNotFoundError


def Withdraw():
    try:
        conobj = orc.connect("system/Tiger@localhost/FREE")
        curobj = conobj.cursor()
        acno = int(input("Enter AC No. from Withdraw: "))
        newbal=int(input("Enter Amount for Withdraw: "))
        if newbal <= 0:
            raise NegativeValueError
        else:
            iq = "update Banking set BAL=BAL - %d  where ACNO=%d" % (newbal, acno)
            curobj.execute(iq)
            conobj.commit()
        if curobj.rowcount > 0:
            print("*"*50)
            print("Withdraw Successfully...!")
        else:
            raise AcNotFoundError
    except ValueError:
        print("Don't Enter Alphabets or Special Characters for Withdrawal Amount")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
    except NegativeValueError:
        print("Invalid Amount...! Try Again...")
    except AcNotFoundError:
        print("Account Not Found...Try Again...!")
