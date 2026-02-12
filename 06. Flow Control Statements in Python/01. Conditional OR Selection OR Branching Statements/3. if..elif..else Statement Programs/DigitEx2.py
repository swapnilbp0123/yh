#program for accepting any Digit and display its Name
#DigitEx2.py
d={0:"Zero",1:"One",2:"Two",3:"Three",4:"Four",5:"Five",6:"Six",7:"Seven",8:"Eight",9:"Nine"}
dig=int(input("Enter Any Digit:")) # d=0 1  2  3 4  5  6  7  8  9
print("{} is {}".format(dig,d.get(dig) if d.get(dig)!=None else "+VE Number" if dig>0 else \
    "-VE Number" if dig<0 and dig not in [-1,-2,-3,-4,-5,-6,-7,-8,-9] else "-VE DIGIT"))