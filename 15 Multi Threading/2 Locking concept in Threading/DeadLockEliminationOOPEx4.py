#Program for Reserving a Ticket
#DeadLockEliminationOOPEx4.py
import threading,time
class Train:
    def reservation(self,nos):
        K.acquire()
        global totnos
        if(nos>totnos):
            print("\tHi:{} , {} Seats are Not Available--try next".format(threading.current_thread().name,nos))
            time.sleep(2)
        else:
            totnos=totnos-nos
            print("\tHi:{} , {} Seats Reserved--Hpy Jrny".format(threading.current_thread().name,nos))
            print("\tAVAILABLE SEATS=",totnos)
            time.sleep(2)
            if(totnos==0):
                print("\tTrain is Full")
        K.release()

#Main Program
totnos=12
K=threading.Lock()
t1=threading.Thread(target=Train().reservation,args=(5,))
t1.name="Rossum"
t2=threading.Thread(target=Train().reservation,args=(5,))
t2.name="Travis"
t3=threading.Thread(target=Train().reservation,args=(6,))
t3.name="Kinney"
t4=threading.Thread(target=Train().reservation,args=(4,))
t4.name="Hunter"
t5=threading.Thread(target=Train().reservation,args=(2,))
t5.name="Dennis"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()
t5.start()