#Program for Showing  Dead  Elimination --Functional Approach
#DeadLockEliminateFunEx.py
import threading,time
def table(n):
    #Get the Lock on table()
    L.acquire()
    if(n<=0):
        print("\t{}---> {} is Invalid Input".format(threading.current_thread().name,n))
    else:
        print("\tMul Table for :{}".format(n))
        for i in range(1,11):
            print("\t{}-->{} x {} ={}".format(threading.current_thread().name,n,i,n*i))
            time.sleep(0.001)
    print("-------------------------------------------------------------")
    #Release the lock
    L.release() #Step-3

#Main Program
#Create an Object of Lock Class 
L=threading.Lock() #Step-1
#Create 4 Sub Threads
t1=threading.Thread(target=table,args=(19,))
t1.name="Rossum"
t2=threading.Thread(target=table,args=(9,))
t2.name="Travis"
t3=threading.Thread(target=table,args=(-7,))
t3.name="Kinney"
t4=threading.Thread(target=table,args=(16,))
t4.name="Hunter"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()

