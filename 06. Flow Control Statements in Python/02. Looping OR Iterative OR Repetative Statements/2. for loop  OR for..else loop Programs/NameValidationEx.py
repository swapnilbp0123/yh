#NameValidationEx.py
name=input("Enter Your Name: ")# Guido Van Rossum
if(name.isspace()):
    print("\tDon't Enter Space for Name")
else:
    if(len(name) in range(1,3)):
        print("\tUr Name should not be one/two letter(s)")
    else:
        words=name.split() # words=[Guido,Van,Rossum]
        if(len(words)==0):
            print("\tU Must Enter Ur name")
        else:
            res=True
            for word in words:
                if(not word.isalpha()):
                    res=False
                    break
            if(res):
                print("\t{} is Valid Name".format(" ".join(words)))
            else:
                print("\t{} is InValid Name".format(name))