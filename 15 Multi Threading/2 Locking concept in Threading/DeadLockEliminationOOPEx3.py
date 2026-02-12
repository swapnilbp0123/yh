#Program for Showing  Dead Lock Occurence --Object Oriented Approach
#DeadLockEliminationOOPEx3.py
import threading,time
class MulTable:
    L=threading.Lock()  # here L is the Class Level data member
    def __init__(self,n):
        self.n=n
    def table(self):
        MulTable.L.acquire()
        if(self.n<=0):
            print("\t{}---> {} is Invalid Input".format(threading.current_thread().name,self.n))
        else:
            print("\tMul Table for :{}".format(self.n))
            for i in range(1,11):
                print("\t{}-->{} x {} ={}".format(threading.current_thread().name,self.n,i,self.n*i))
                time.sleep(1)
            print("-------------------------------------------------------------")
        MulTable.L.release()

#Main Program
#Create 4 Sub Threads
t1=threading.Thread(target=MulTable(19).table)
t1.name="Rossum"
t2=threading.Thread(target=MulTable(9).table)
t2.name="Travis"
t3=threading.Thread(target=MulTable(7).table)
t3.name="Kinney"
t4=threading.Thread(target=MulTable(16).table)
t4.name="Hunter"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()

