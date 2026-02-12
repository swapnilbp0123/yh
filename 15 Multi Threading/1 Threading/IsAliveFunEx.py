#Program for showing the  Execution Status of sub thread
#IsAliveFunEx.py
import threading
def welcome():
	print("\tWelcome() executed by:{}".format(threading.current_thread().name))


#Main Program
print("Program Execution Started by:{}".format(threading.current_thread().name))
#Create a  sub thread 
t1=threading.Thread(target=welcome )
print("\tExecution Status of t1 before start=",t1.is_alive()) # False
t1.start()
print("\tExecution Status of t1 after start=",t1.is_alive()) # True