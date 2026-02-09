class DeliveryAgent:
    def __init__(self,name,rating,ph_no):
        self.name=name
        self.rating=rating
        self.ph_no=ph_no
 
class Restaurant:
    class FoodItem:
        def __init__(self,name,price,rating,is_veg):
            self.name=name
            self.price=price
            self.rating=rating
            self.is_veg=is_veg
    def __init__(self,name,address,rating):
        self.name=name
        self.address=address
        self.rating=rating
        self.pizza=Restaurant.FoodItem('Pizza',500,4.5,'False')
    def assign_delivery_agent(self,agent):
        self.agent=agent

def main():
    r=Restaurant('XYZ','Bnglr',4.7)
    steve=DeliveryAgent('Steve',4.5,9933928222)
    r.assign_delivery_agent(steve)
    print(r.pizza.price)
    print(r.agent.name)
    #print(pizza.price) - it's not work
    #print(steve.name) - it's work
    del r
    #print(r.pizza.price)
    #print(r.agent.name)
    print(steve.name)
    #print(pizza.price)
    
if __name__ == '__main__':
    main()