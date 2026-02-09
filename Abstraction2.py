from math import pi
from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self):
        self.area=0
    @abstractmethod
    def take_input(self):
        pass
    @abstractmethod
    def find_area(self):
        pass
    @abstractmethod
    def disp_area(self):
        pass

class Circle(Shape):
    def __init__(self):
        self.r=0
        super().__init__()
    def take_input(self):
        self.r=int(input('Enter the radius:'))
    def find_area(self):
        self.area= pi*self.r**2
    def disp_area(self):
        print(f'Circle Area:{self.area}')

class Rectangle(Shape):
    def __init__(self):
        self.l=0
        self.b=0
        super().__init__()
    def take_input(self):
        self.l=int(input('Enter the length:'))
        self.b=int(input('Enter the breadth:'))
    def find_area(self):
        self.area=self.l*self.b
    def disp_area(self):
        print(f'Rectangle Area:{self.area}')

class Triangle(Shape):
    def __init__(self):
        self.h=0
        self.b=0
        super().__init__()
    def take_input(self):
        self.h=int(input('Enter the height:'))
        self.b=int(input('Enter the base:'))
    def find_area(self):
        self.area=(self.h*self.b)/2
    def disp_area(self):
        print(f'Triangle Area:{self.area}')

def geometric_shape(ref):
    ref.take_input()
    ref.find_area()
    ref.disp_area()

def main():
    c=Circle()
    r=Rectangle()
    t=Triangle()

    geometric_shape(c)
    geometric_shape(r)
    geometric_shape(t)

main()