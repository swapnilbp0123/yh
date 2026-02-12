#FunctionsTestEx1.py
#welcome("Rossum")----Name Error
def welcome(name):
    print("\tHi {}, Wel come to Functional Programming".format(name))
    print("\tAll Students Must Learn Functions well")

#Main Program
if __name__ == "__main__":
    print("I am after Function Definition")
    print("Type of wlcome=",type(welcome)) # <class 'function'>
    welcome("Rossum") # Function Call
    print("------------------------------------")
    welcome("Travis") # Function Call
    print("------------------------------------")
    welcome("Jhon Hunter") # Function Call