class Citizen:
    nationality='Indian' #static variable
    def __init__(self,name,age,gender,state):
        self.name=name
        self.age=age
        self.gender=gender
        self.state=state
    def display(self):
        print(self.name)
        print(self.age)
        print(self.gender)
        print(self.state)
        print(self.nationality)
def main():
    marty=Citizen('Marty',24,'Male','Tamil Nadu')
    dany=Citizen('Dany',23,'Male','Andhra Pradesh')
    janaki=Citizen('Janaki',22,'Female','Kerala')

    '''marty.display()
    dany.display()
    janaki.display()'''

    '''print(marty.__dict__)
    print(dany.__dict__)
    print(janaki.__dict__)
    print(Citizen.__dict__)'''
    print(Citizen.__dict__['nationality'])
    print(Citizen.nationality)
if __name__=='__main__':
    main()