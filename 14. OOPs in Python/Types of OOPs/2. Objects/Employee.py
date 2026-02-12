#Employee.py<---Module Name
class Employee:
    def setEmpValues(self,eno,ename,salary):
        self.eno = eno
        self.name = ename
        self.sal = salary
    def getEmpValues(self):
        print("{}\t\t{}\t\t{}".format(self.eno,self.name,self.sal))