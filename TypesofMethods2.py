#2.Static Method..
class BmwCar:
    def __init__(self,name,cc,color):
        self.name=name
        self.cc=cc
        self.color=color
    def start_engine(self):
        print(self.name,'engine is starting..')
    
    @staticmethod
    def kms_to_miles(kms):
        print(kms*1.6)

def main():
    c=BmwCar('BMW',2100,'black')
    c.start_engine() #BmwCar.start_engine(c)
    BmwCar.kms_to_miles(2)
    c.kms_to_miles(2) #BmwCar.kms_to_miles(2)
if __name__ == '__main__':
    main()
        