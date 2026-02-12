#Program for showing the functionality setName() and getName()
#SetGetNameEx.py
import threading
def welcome():
    print("\tWelcome() executed by:{}".format(threading.current_thread().name))


#Main Program
print("Program Execution Started by:{}".format(threading.current_thread().name))
#Create a  sub thread 
t1=threading.Thread(target=welcome )
#print("Main Program:Sub Thread Name=",t1.getName())---Not Recommented to use getName() , use 'name' attribute
print("Main Program:Sub Thread Name=",t1.name) # Getting the Default Name of the thread
#t1.setName("KVR")------Not Recommented to use setName() , use 'name' attribute
t1.name="KVR" # Setting the User-Friendly Name to the Thread
print("Main Program:Sub Thread Name=",t1.name)
t1.start()