import oracledb as orc
def Open_account():
    try:
        conobj=orc.connect("system/Tiger@localhost/FREE")
        curobj=conobj.cursor()
        acno=int(input("Enter only 4 digit AC No: "))
        if len(str(acno))!=4:
            print(" Account number must be exactly 4 digits.")
            return
        pin = int(input("Enter 4 digit PIN: "))
        if len(str(pin))!=4:
            print(" PIN number must be exactly 4 digits.")
            return
        aname=input("Enter Holder Name: ")
        bal=float(input("Enter Balance: "))

        bname=input("Enter Bank Name:")

        iq="insert into Banking values(%d,'%s',%f,%d,'%s')" % (acno,aname,bal,pin,bname)
        curobj.execute(iq)
        conobj.commit()
        print("*"*50)
        print("Account Created Successfully...!")
    except orc.DatabaseError as db:
        print("Problem in Oracle DB:", db)
