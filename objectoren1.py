class car:
    def __init__(self):
        self.brand='BMW'
        self.cc=2100
        self.color='black'
    def start_engine(self):
        print("Engine is starting..")
    def shift_gear(self):
        print("Shifting gear..")
    def accelerate(self):
        print("Car is accelerating..")
def main():
    print("The first car:")
    c1=car()
    print(c1.brand)
    print(c1.cc)
    print(c1.color)
    c1.start_engine()
    c1.shift_gear()
    c1.accelerate()
    print("-----------------------")
    print("The second car:")
    c2=car()
    print(c2.brand)
    print(c2.cc)
    print(c2.color)
    c2.start_engine()
    c2.accelerate()
    c2.shift_gear()
if __name__=='__main__':
    main()