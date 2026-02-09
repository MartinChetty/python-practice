class AccountHolder:
    def __init__(self):
        self._bal=10000
    def get_bal(self):
        return self._bal
    def set_bal(self,amount):
        if amount > 0:
            self._bal=amount
        else:
            print("Invalid Amount..")
ah=AccountHolder()
print(ah.get_bal())
ah.set_bal(-20000)
print(ah.get_bal())
print(ah._bal) #Data Mangling..
ah._bal=-20000
print(ah._bal)
print(ah.__dict__)