#ClassLevelMethodEx2.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs="PYTHON" # OR Student.crs="PYTHON"
        cls.getcity()  # OR Student.getcity()
    @classmethod
    def getcity(cls):
        cls.city="HYD"  # OR Student.city="HYD"

#Main Program
Student.getcrs() # calling Class Level Method
print("Student Course=",Student.crs)
print("Student City=",Student.city)