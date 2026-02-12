#Program for Showing the Internal Flow of MainThread
#DefaultThreadInternalFlow.py
import threading
def hello():
    print("\thello() executed by:",threading.current_thread().name)
def welcome():
    print("\twelcome() executed by:",threading.current_thread().name)
def hi():
    print("\thi() executed by:",threading.current_thread().name)

#Main Program
print("Program Execution Started:",threading.current_thread().name)
hello()
welcome()
hi()
print("Program Execution Ended:",threading.current_thread().name)