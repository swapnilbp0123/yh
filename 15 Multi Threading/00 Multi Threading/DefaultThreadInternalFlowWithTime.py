#Program for Showing the Internal Flow of MainThread with Time
#DefaultThreadInternalFlowWithTime.py
import threading,time
def  square(lst):
    for val in lst:
        print("\t{}---->square({})={}".format(threading.current_thread().name,val,val**2))
        time.sleep(1)
def  cube(lst):
    for val in lst:
        print("\t{}---->cube({})={}".format(threading.current_thread().name,val,val**3))
        time.sleep(1)

#Main Program
bt=time.time()
print("Program Execution Started:",threading.current_thread().name)
lst=[12,17,8,-4,26,37,13,9]
square(lst)
print("------------------------------------------------------------------")
cube(lst)
print("Program Execution Ended:",threading.current_thread().name)
et=time.time()
print("Total Execution of Taken by Default Thread=",(et-bt))