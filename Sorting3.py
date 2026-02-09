class Footballer:
    def __init__(self,name,goals,asist):
        self.name=name
        self.goals=goals
        self.asist=asist
    def display(self):
        print(self.__dict__)

    def __lt__(self,other):
        if self.goals < other.goals:
            return True
        else:
            return False
    
    def __gt__(self,other):
        if self.goals > other.goals:
            return True
        else:
            return False
    
def main():
    f1=Footballer('Messi',650,400)
    f2=Footballer('Ronaldo',750,500)
    f1.display()
    f2.display()
    print(f1<f2) #f1.__lt__(f2)
    print(f1>f2) #f1.__gt__(f2)

main()