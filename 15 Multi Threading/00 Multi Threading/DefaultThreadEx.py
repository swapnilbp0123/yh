#Program for Showing Default Thread Name
#DefaultThreadEx.py
import threading
tname=threading.current_thread().name
print("Default Thread Name=",tname)
print("Numbner of Threads=",threading.active_count())