#Program for Demonstrating the need of Default Arguments
#DefaultArgsEx3.py
def dispstudinfo(sno,sname,marks,crs="PYTHON",cnt="INDIA"): 
	print("\t{}\t{}\t{}\t{}\t{}".format(sno,sname,marks,crs,cnt))

#Main Program
print("-"*50)
print("\tSNO\tNAME\tMARKS\tCOURSE\tCOUNTRY")
print("-"*50)
dispstudinfo(100,"RS",45.67) # Function Call- with 3 Pos Arguments
dispstudinfo(200,"TR",25.17) # Function Call- with 3 Pos Arguments
dispstudinfo(300,"DR",75.27) # Function Call- with 3 Pos Arguments
dispstudinfo(400,"SR",42.27) # Function Call- with 3 Pos Arguments
dispstudinfo(500,"KV",42.27,"JAVA") # Function Call- with 4 Pos Arguments
dispstudinfo(600,"DT",22.27,cnt="USA") # Function Call- with 3 Pos Arguments
dispstudinfo(sname="PT",crs="HTML",sno=700,cnt="RSA",marks=33.33) # Function Call- with 4 Keyword Arguments
dispstudinfo(marks=44.44,sname="SS",sno=800)
dispstudinfo(900,"PR",55.55,crs={"crs1":"JAVA","cr2":"PYTHON"})
print("-"*50)