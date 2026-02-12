# Python program to check whether a list contains a sublist.

ml = [1, 2, 3, 4, 5]
sl = [2,3]
tl = []
i = 0
decider = False
while i < len(ml):
    tl = ml[i:i+len(sl)]
    if tl == sl:
        print ("Main List Contains Sub List")
        decider = True
        break
    i += 1
if not decider:
    print("Main List Doesn't Contains Sub List")