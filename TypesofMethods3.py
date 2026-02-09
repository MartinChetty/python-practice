#3.class method..
# wheneven we need factory method we can use class method..

class BmwCar:
    def __init__(self,name,cc,color):
        self.name=name
        self.cc=cc
        self.color=color
    @classmethod
    def x1(cls):                              # this are called 
        return cls('x1',1998,'black')         # factory method
    @classmethod
    def series5(cls):
        return cls('series5',2993,'black')
    @classmethod
    def i8(cls):
        return cls('i8',1499,'black')
    def display(self):
        print(self.name)
        print(self.cc)
        print(self.color)
def main():
    c1=BmwCar.x1()
    c2=BmwCar.series5()
    c3=BmwCar.i8()
    c1.display()
    c2.display()
    c3.display()

if __name__ == '__main__':
    main()