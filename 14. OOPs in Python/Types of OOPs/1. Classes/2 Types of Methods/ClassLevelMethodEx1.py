#ClassLevelMethodEx1.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs="PYTHON" # OR Student.crs="PYTHON"

#Main Program
Student.getcrs() # calling Class Level Method
print("Student Course=",Student.crs)
