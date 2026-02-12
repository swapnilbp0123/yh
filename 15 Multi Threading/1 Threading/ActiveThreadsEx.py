#program for Finding Number of active threads in Python Program
#ActiveThreadsEx.py
import threading
print("Default Name of the Thread=",threading.current_thread().name)
noat=threading.active_count()
print("By Deafult, Number of active threads=",noat)