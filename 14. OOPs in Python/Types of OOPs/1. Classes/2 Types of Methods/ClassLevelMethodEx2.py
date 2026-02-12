#ClassLevelMethodEx2.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs="PYTHON" # OR Student.crs="PYTHON"
    @classmethod
    def getcity(cls):
        cls.city="HYD"  # OR Student.city="HYD"

#Main Program
Student.getcrs() # calling Class Level Method
Student.getcity()
print("Student Course=",Student.crs)
print("Student City=",Student.city)
