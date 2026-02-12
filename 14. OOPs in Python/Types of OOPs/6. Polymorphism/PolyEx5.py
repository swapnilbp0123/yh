#PolyEx6.py
class Circle:
    def area(self): # orginal Method
        self.r=float(input("Enter the radius of the circle: "))
        self.ac=3.14*self.r**2
        print("Area of the circle is ",self.ac)
        print("------------------------------------")
class Square:
    def area(self): # Original Method
        self.s=float(input("Enter the side  of the square: "))
        self.sa=self.s*self.s
        print("Area of the Square=",self.sa)
        print("------------------------------------")
class Rectangle(Circle,Square):
    def area(self): # Overridden Method
        self.L=float(input("Enter the length of the rectangle: "))
        self.B=float(input("Enter the Breadthof the rectangle: "))
        self.ar=self.L*self.B
        print("Area of the rectangle=",self.ar)
        print("------------------------------------")
        super().area()
        Square.area(self)

#Main Program
ro=Rectangle()
ro.area()