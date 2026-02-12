#Program for Demonstrating The Need of Dict Comprehension
#DictCompEx2.py
lst=["Python","Java","HTML","Spark","Scala"]
dobj={word:len(word) for word in lst}
for w, wl in dobj.items():
	print("\t{}--->{}".format(w,wl))