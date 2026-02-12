#program for Demonstrating the Execution Process of Inner loops-for loop in for loop
#InnerLoopEx1.py
for i in range(1,6): # Inner loop
    print("-"*50)
    print("Outer loop-Val of i=",i)
    print("-" * 50)
    for j in range(1,4): # Inner loop
        print("\tInner loop-Val of j=", j)
    else:
        print("\tOuter-off Inner loop")
        print("-" * 50)
else:
    print("Outer-off outer loop")
    print("-" * 50)