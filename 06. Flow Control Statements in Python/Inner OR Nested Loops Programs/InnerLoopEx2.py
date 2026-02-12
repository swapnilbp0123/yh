#program for Demonstrating the Execution Process of Inner loops-while loop in while loop
#InnerLoopEx2.py
i=1
while(i<=5): # Inner loop
    print("-"*50)
    print("Outer loop-Val of i=",i)
    print("-" * 50)
    j=1
    while(j<=3): # Inner loop
        print("\tInner loop-Val of j=", j)
        j=j+1
    else:
        i=i+1
        print("\tOuter-off Inner loop")
        print("-" * 50)
else:
    print("Outer-off outer loop")
    print("-" * 50)

