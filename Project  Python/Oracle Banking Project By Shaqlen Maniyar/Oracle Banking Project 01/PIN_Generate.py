import oracledb as orc

def Pin_update():
    try:
        conobj = orc.connect("system/Tiger@localhost/FREE")
        curobj = conobj.cursor()
        acno = int(input("Enter AC No. for Updating PIN: "))
        newpin=int( input("Enter New PIN: "))

        iq = "update Banking set PIN=%d where ACNO=%d" % (newpin, acno)
        curobj.execute(iq)
        conobj.commit()
        if curobj.rowcount > 0:
            print("*"*50)
            print("PIN Updated Successfully...!")
        else:
            print("AC Number Does not Exist...")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)

import random

def generate_pin():
    pin = random.randint(1000, 9999)
    print("Generated PIN:", pin)


