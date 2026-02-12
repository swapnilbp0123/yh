#College.py<---Module Name
from Univ import Univ
class College(Univ):
    def getcollegedet(self):
        self.cname=input("Enter College Name:")
        self.cloc=input("Enter College Location:")
    def dispcollegedet(self):
        print("-"*50)
        print("\tCollege Name:",self.cname)
        print("\tCollege Location:",self.cloc)
        print("-"*50)