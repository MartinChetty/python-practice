class AccountHolder:
    def __init__(self):
        self.__bal=10000
    def get_bal(self):
        return self.__bal
    def set_bal(self,amount):
        if amount > 0:
            self.__bal=amount
        else:
            print("Invalid Amount..")
ah=AccountHolder()
print(ah.get_bal())
ah.set_bal(-20000)
print(ah.get_bal())
print(ah._AccountHolder__bal) #Data Mangling..
ah.__bal=20000 #ah.__dict__['__bal']=20000
print(ah._AccountHolder__bal)
print(ah.__dict__)