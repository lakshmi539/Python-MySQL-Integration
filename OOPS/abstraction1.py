from abc import  ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def area(self):
        r=5
        res=3.14*r*r
        print("Area of a circle:",res)
class Rectangle(Shape):
    def area(self):
        l=5
        b=5
        res=l*b
        print("Area of a rectangle:",res)

c=Circle()
c.area()
r=Rectangle()
r.area()