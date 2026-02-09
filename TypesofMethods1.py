#1.Instance Method Working..
class BmwCar:
    def __init__(self,name,cc,color):
        self.name=name
        self.cc=cc
        self.color=color
    def start_engine(self):
        print(self.name,'engine is starting..')
def main():
    c=BmwCar('BMW',2100,'black')
    c.start_engine() #BmwCar.start_engine(c)
if __name__ == '__main__':
    main()
        