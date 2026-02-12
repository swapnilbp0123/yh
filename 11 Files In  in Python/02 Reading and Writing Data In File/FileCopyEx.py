#program for Copying the content of One File into another File
#FileCopyEx.py
def filecopy():
    try:
        srcfile=input("Enter Source File: ") # sample.py source file
        with open(srcfile,"r") as rp:
            dstfile=input("Enter Destination File: ") # swapnil destination file madhe copy kel ahe
            with open(dstfile,"a") as wp:
                #Read the Source File Data
                srcfiledata=rp.read()
                #write the source file data to dest file
                wp.write(srcfiledata)
                print("Source file Data copied into Dest File")
    except FileNotFoundError:
        print("Source File Does not Exist")
#Main Program
filecopy()