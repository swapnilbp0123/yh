#ConvertIntoUpperEx.py
line=input("Enter Line of Text:") #line="PyThon IS an OOp Lang"
uc=""
print("-"*50)
for ch in line:
    if ord(ch) in range(97,123):
        uc=uc+chr(ord(ch)-32)
    else:
        uc=uc+ch
else:
    print("Given Line=",line)
    print("Upper Case=",uc)
print("-"*50)
print("\t Program executed completed")