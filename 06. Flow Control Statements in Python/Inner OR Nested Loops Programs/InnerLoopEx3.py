#program for Demonstrating the Execution Process of Inner loops-for loop in while loop
#InnerLoopEx3.py
i=5
while(i>=1): # Inner loop
    print("-"*50)
    print("Outer loop-Val of i=",i)
    print("-" * 50)
    for j in range(3,0,-1): # Inner loop
        print("\tInner loop-Val of j=", j)
    else:
        i=i-1
        print("\tOuter-off Inner loop")
        print("-" * 50)
else:
    print("Outer-off outer loop")
    print("-" * 50)

