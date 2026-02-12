#program for Demonstrating the Execution Process of Inner loops-while loop in for loop
#InnerLoopEx4.py
for i in range(1,6): # Inner loop
    print("-"*50)
    print("Outer loop-Val of i=",i)
    print("-" * 50)
    j=3
    while(j>=1): # Inner loop
        print("\tInner loop-Val of j=", j)
        j=j-1
    else:
        print("\tOuter-off Inner loop")
        print("-" * 50)
else:
    print("Outer-off outer loop")
    print("-" * 50)