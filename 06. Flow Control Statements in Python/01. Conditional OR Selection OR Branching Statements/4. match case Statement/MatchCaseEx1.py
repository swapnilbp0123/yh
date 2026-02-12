#program Temp Conversion Calculation
#MatchCaseEx1.py
import sys
print("="*50)
print("\tTemp Conversion Calculator")
print("="*50)
print("\t\t1.C to F")
print("\t\t2.C to K")
print("\t\t3.F to C")
print("\t\t4.F to K")
print("\t\t5.K to F")
print("\t\t6.K to C")
print("\t\t7.Exit")
print("="*50)
ch=int(input("Enter UR Choice:"))
match(ch):
    case 1:
        C=float(input("Enter Temp in Terms of C:"))
        F = C * (9 / 5) + 32
        print("Temp in C:{}".format(C))
        print("Temp in F:{}".format(F))
    case 2:
        C = float(input("Enter Temp in Terms of C:"))
        K = C + 273.15
        print("Temp in C:{}".format(C))
        print("Temp in K:{}".format(K))
    case 3:
        F = float(input("Enter Temp in Terms of F:"))
        C = (F - 32) * (5 / 9)
        print("Temp in F:{}".format(F))
        print("Temp in C:{}".format(C))
    case 4:
        F = float(input("Enter Temp in Terms of F:"))
        K = (F - 32) * (5 / 9) + 273.15
        print("Temp in F:{}".format(F))
        print("Temp in K:{}".format(K))
    case 5:
        K = float(input("Enter Temp in Terms of K:"))
        F = (K - 273.15)*(9 / 5) + 32
        print("Temp in K:{}".format(K))
        print("Temp in F:{}".format(F))
    case 6:
        K = float(input("Enter Temp in Terms of K:"))
        C = K - 273.15
        print("Temp in K:{}".format(K))
        print("Temp in C:{}".format(C))
    case 7:
        print("Thx for Using Program")
        sys.exit()
    case _:
        print("Ur Selection of Operation is Wrong-Try Again")
print("Program execution completed")