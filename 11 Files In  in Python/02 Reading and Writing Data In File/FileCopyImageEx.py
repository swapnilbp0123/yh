#program for Copying an Image
#FileCopyImageEx.py
def filecopy():
    try:
        with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\11 Files In  in Python\\02 Reading and Writing Data In File\\kvr.jpeg","rb") as rp:
            with open("pythonfac.png","wb") as wp:
                #Read the Source File Data
                srcfiledata=rp.read()
                #write the source file data to dest file
                wp.write(srcfiledata)
                print("Image Copied")
    except FileNotFoundError:
        print("Source File Does not Exist")
#Main Program
filecopy()