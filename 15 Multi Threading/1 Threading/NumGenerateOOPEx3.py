#program for Generating 1 to N Numbers by using Threads---By using OBject Oriented approach
#NumGenerateOOPEx3.py
import threading,time  #Step-1
class Numbers: #Step-2
    def __init__(self,n):
        self.n=n
    def  generate(self): #Step-3
        if(self.n<=0):
            print("\t{}---> {} is invalid Input".format(threading.current_thread().name,self.n))
        else:
            print("Numbers within:{}".format(self.n))
            for i in range(1,self.n+1):
                print("\tValue of i={}".format(i))
                time.sleep(0.25)
        
#main program
n=int(input("Enter How Many Numbers u want to generate:"))
no=Numbers(n)
t1=threading.Thread(target=no.generate) #Step-4
t1.start() #Step-5