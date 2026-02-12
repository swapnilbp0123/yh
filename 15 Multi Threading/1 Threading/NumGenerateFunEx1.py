#program for Generating 1 to N Numbers by using Threads---By using functional approach
#NumGenerateFunEx1.py
import threading,time  #Step-1
def  generate(n): #Step-2
    if(n<=0):
        print("\t{}---> {} is invalid Input".format(threading.current_thread().name,n))
    else:
        print("Numbers within:{}".format(n))
        for i in range(1,n+1):
            print("\tValue of i={}".format(i))
            time.sleep(0.25)
        
#main program
t1=threading.Thread(target=generate,args=(int(input("Enter How Many Numbers u want to generate:")),)) #Step-3
t1.start() #Step-4