#PolyEx7.py
class Circle:
    def __init__(self): # orginal Constructor
        self.r=float(input("Enter the radius of the circle: "))
        self.ac=3.14*self.r**2
        print("Area of the circle is ",self.ac)
        print("------------------------------------")
class Square(Circle):
    def __init__(self): # Overridden Constructor
        self.s=float(input("Enter the side  of the square: "))
        self.sa=self.s*self.s
        print("Area of the Square=",self.sa)
        print("------------------------------------")
        super().__init__()

class Rectangle(Square):
    def __init__(self): # Overridden Constructor
        self.L=float(input("Enter the length of the rectangle: "))
        self.B=float(input("Enter the Breadth of the rectangle: "))
        self.ar=self.L*self.B
        print("Area of the rectangle=",self.ar)
        print("------------------------------------")
        super().__init__()

#Main Program
ro=Rectangle()