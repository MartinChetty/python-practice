#super() using in Single Inheritance..
class Customer:
    def __init__(self,name,address,ph_no):
        self.name=name
        self.address=address
        self.ph_no=ph_no
    def place_order(self,dish):
        cost=0
        del_charges=50
        if dish=='pizza':
            cost=500+del_charges
        else:
            cost=250+del_charges
        return cost
class PlatinumCustomer(Customer):
    def __init__(self, name, address, ph_no,plat_id):
        super().__init__(name, address, ph_no)
        self.plat_id=plat_id
    def place_order(self, dish):
        del_charges=50
        return (super().place_order(dish)-del_charges)*0.95 #free del_charges and 5% discount applied

def main():
    p=PlatinumCustomer('marty','cisco',99448830033,11)
    print(p.place_order('pizza'))
if __name__=='__main__':
    main()
        