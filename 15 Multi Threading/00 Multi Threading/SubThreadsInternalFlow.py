#Program for Showing the Internal Flow of Sub Threads and  MainThread
#SubThreadsInternalFlow.py
import threading
def hello():
    print("\thello() executed by:",threading.current_thread().name)
def welcome():
    print("\twelcome() executed by:",threading.current_thread().name)
def hi():
    print("\thi() executed by:",threading.current_thread().name)

#Main Program
print("Program Execution Started:",threading.current_thread().name)
#Create 3 Sub Threads
t1=threading.Thread(target=hello) # Here t1 is an sub thread object whose name is thread-1
t1.name="Shrvan"
t2=threading.Thread(target=welcome) # Here t2 is an sub thread object whose name is thread-2
t2.name="Vishnu"
t3=threading.Thread(target=hi) # Here t3 is an sub thread object whose name is thread-3
t3.name="Krushna"
#dispatch the sub threads
t1.start()
t2.start()
t3.start()
#join the threads
t1.join()
t2.join()
t3.join()
print("Program Execution Ended:",threading.current_thread().name)