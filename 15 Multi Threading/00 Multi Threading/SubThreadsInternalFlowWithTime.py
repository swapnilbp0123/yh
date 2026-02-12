#Program for Showing the Internal Flow of Sub Threads with MainThread along with Time
#SubThreadsInternalFlowWithTime.py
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
#Create Two Threads
lst=[12,17,8,-4,26,37,13,9]
t1=threading.Thread(target=square, args= (lst, ))
t1.name="Nagesh"
t2=threading.Thread(target=cube, args= (lst, ))
t2.name="Vishnu"
#dispacth sub threads
t1.start()
t2.start()
#Join the threads
t1.join()
t2.join()
print("Program Execution Ended:",threading.current_thread().name)
et=time.time()
print("Total Execution of Taken by Sub Threads=",(et-bt))