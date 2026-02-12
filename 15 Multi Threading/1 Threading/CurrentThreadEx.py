#CurrentThreadEx.py
import threading
t=threading.current_thread()
print("Default Thread =",t.name)
print("-------------------------OR---------------------------")
print("Default Thread =",threading.current_thread().name)