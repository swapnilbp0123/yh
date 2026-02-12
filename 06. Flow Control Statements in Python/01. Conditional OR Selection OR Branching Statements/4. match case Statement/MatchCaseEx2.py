#program for Base Conversion Calculator
#MatchCaseEx2.py
import sys
s="""** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
Base Conversion Calculator
** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *
I.  Dec to Binary
    Dec to Octal
    Dec to Hexa
II. Binary to Dec 
    Binary to Oct 
    Binary to Hexa
III.Octal to Dec 
    Octal to Binary
    Octal to Hexa
IV. Hexa to Dec 
    Hexa to Binary
    Hexa to Octal
V:  Exit
****** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** *"""
print(s)
ch=input("Enter UR Choice:")
match(ch):
    case "I":
        dv=int(input("Enter Decimal Number System Value:"))
        bv=bin(dv)
        ov=oct(dv)
        hv=hex(dv)
        print("Decimal Number System Value={}".format(dv))
        print("bin({})={}".format(dv,bv))
        print("Oct({})={}".format(dv,ov))
        print("Hex({})={}".format(dv,hv))

    case "II":
        bv = input("Enter Binary Number System Value preceded with 0b/0B:")
        dv=int(bv,2)
        bv=bin(dv)
        ov=oct(dv)
        hv=hex(dv)
        print("Binary Number System Value={}".format(bv))
        print("dec({})={}".format(bv, dv))
        print("Oct({})={}".format(bv, ov))
        print("Hex({})={}".format(bv, hv))
    case "III":
        ov = input("Enter Octal Number System Value preceded with 0o/0O:")
        dv = int(ov, 8)
        bv = bin(dv)
        hv = hex(dv)
        print("Octal Number System Value={}".format(ov))
        print("dec({})={}".format(ov, dv))
        print("bin({})={}".format(ov, bv))
        print("Hex({})={}".format(ov, hv))
    case "IV":
        hv = input("Enter Hexa Decimal Number System Value preceded with 0x/0X:")
        dv = int(hv, 16)
        bv = bin(dv)
        ov = oct(dv)
        print("Hexa Decimal Number System Value={}".format(hv))
        print("dec({})={}".format(hv, dv))
        print("Bin({})={}".format(hv, bv))
        print("Oct({})={}".format(hv, ov))
    case "V":
        print("Thx for Using Program")
        sys.exit()
    case _:
        print("UR Selection of Operation is Wrong -try again")