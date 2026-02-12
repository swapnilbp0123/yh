#program for Demonstrating the Need of Data Encapsulation
#Account1.py<----Module Name
class Account:
    def __init__(self):
        self.__acno=123
        self.cname="Rossum"
        self.__bal=3.4
        self.__pin=7898
        self.bname="SBI"