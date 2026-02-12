#Program for Showing  Dead Lock Occurence --Object Oriented Approach
#DeadLockEliminationOOPEx2.py
import threading,time
class MulTable:
    L=threading.Lock()  # here L is the Class Level data member
    def table(self,n):
        MulTable.L.acquire()
        if(n<=0):
            print("\t{}---> {} is Invalid Input".format(threading.current_thread().name,n))
        else:
            print("\tMul Table for :{}".format(n))
            for i in range(1,11):
                print("\t{}-->{} x {} ={}".format(threading.current_thread().name,n,i,n*i))
                time.sleep(1)
            print("-------------------------------------------------------------")
        MulTable.L.release()

#Main Program
#Create 4 Sub Threads
t1=threading.Thread(target=MulTable().table,args=(19,))
t1.name="Rossum"
t2=threading.Thread(target=MulTable().table,args=(9,))
t2.name="Travis"
t3=threading.Thread(target=MulTable().table,args=(-7,))
t3.name="Kinney"
t4=threading.Thread(target=MulTable().table,args=(16,))
t4.name="Hunter"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()

