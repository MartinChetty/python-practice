class Customer:
    def __init__(self,name,ph,email):
        self.name=name
        self.ph=ph
        self.email=email
class PlatinumCustomer(Customer):
    def __init__(self, name, ph, email,plat_id):
        super().__init__(name,ph,email) #Constructor Chaining..
        self.plat_id=plat_id
    def display(self):
        print(self.__dict__)

def main():
    p=PlatinumCustomer('Martin',9966095810,'marty@example.com',11)
    p.display()

if __name__=='__main__':
    main()
       