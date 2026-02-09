class AccountHolder:
    def __init__(self):
        self.__bal=10000
    @property
    def bal(self):
        print("get_bal() called..")
        return self.__bal
    @bal.setter
    def bal(self,amount):
        print("set_bal() called..")
        if amount > 0:
            self.__bal=amount
        else:
            print("Invalid Amount..")

    #bal=property(get_bal,set_bal)

ah=AccountHolder()
print(ah.bal)
ah.bal=20000
print(ah.bal)