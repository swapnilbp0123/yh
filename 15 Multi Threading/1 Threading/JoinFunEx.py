#Program for demonstrating the need of join()
#JoinFunEx.py
import threading,time
def welcome():
	print("\tWelcome() executed by:{}".format(threading.current_thread().name))
	time.sleep(5)
	print("\t{} Comes-out-off sleep ".format(threading.current_thread().name))
def hello():
	print("\thello() executed by:{}".format(threading.current_thread().name))
	time.sleep(5)
	print("\t{} Comes-out-off sleep ".format(threading.current_thread().name))

#Main Program
print("Program Execution Started by:{}".format(threading.current_thread().name)) # MainThread
#Create Two  sub threads
t1=threading.Thread(target=welcome )
t2=threading.Thread(target=hello )
print("\tNumber Active Threads=",threading.active_count()) # 1
#dispatch the sub threads
t1.start()
t2.start()
print("\tNumber Active Threads after start=",threading.active_count()) # 3
t1.join()
t2.join()
print("\tNumber Active Threads after join()=",threading.active_count()) # 1
print("Program Execution Ended:",threading.current_thread().name)