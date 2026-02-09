class FootBaller:
    def __init__(self,name,team,goals):
        self.name=name
        self.team=team
        self.goals=goals
    def shooting(self):
        print(self.name,'is Shooting..')
    def passing(self):
        print(self.name,'is Passing..')
    def running(self):
        print(self.name,'is Running..')
    def display(self):
        print('Name:',self.name)
        print('Team:',self.team)
        print('Goals:',self.goals)
        print('Age:',self.age)
        print('Jersey_No:',self.jersey_no)
def main():
    ronaldo=FootBaller('Cristiano Ronaldo','Juventus',746)
    setattr(ronaldo,'age',35)    #ronaldo.age=35
    setattr(ronaldo,'jersey_no',7)    #ronaldo.jersey_no=7

    #ronaldo.display()
    '''print(ronaldo.name)
    print(getattr(ronaldo,'name'))

    print(hasattr(ronaldo,'name'))
    print(hasattr(ronaldo,'gender'))'''

    print(ronaldo.__dict__)
    print(ronaldo.name)
    print(ronaldo.__dict__['name'])
    print("His actions are:")
    ronaldo.shooting()
    ronaldo.passing()
    ronaldo.running()
    '''print("----------------------------------")
    messi=FootBaller('Messi','Barcelona',700)
    messi.display()
    print("His actions are:")
    messi.shooting()
    messi.passing()
    messi.running()'''
if __name__=='__main__':
    main()