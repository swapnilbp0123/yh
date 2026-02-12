#Univ.py<--Module Name
class Univ:
    def getunivdet(self):
        self.uname=input("Enter University Name:")
        self.uloc=input("Enter University Location:")
    def dispunivdet(self):
        print("-"*50)
        print("\tUniversity Name:",self.uname)
        print("\tUniversity Location:",self.uloc)
        print("-"*50)
