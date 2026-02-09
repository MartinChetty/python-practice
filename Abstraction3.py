from abc import ABC, abstractmethod

class FundTransfer(ABC):

    def __init__(self,account_number,balance):
        self.__account_number=account_number
        self.__balance=balance

    @property
    def account_number(self):
        return self.__account_number
    @account_number.setter
    def account_number(self,account_number):
        if len(str(account_number)) == 10:
            self.__account_number=account_number

    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self,balance):
        if balance > 0:
            self.__balance=balance

    def validate(self,amount):
        if len(str(self.account_number)) == 10 and amount < self.balance and amount > 0:
            return True
        return False
    
    @abstractmethod
    def tranfer(self,amount):
        pass

class NEFTTransfer(FundTransfer):
    def __init__(self, account_number, balance):
        super().__init__(account_number, balance)
    def tranfer(self, amount):
        sc=amount * 0.05
        if (amount + sc) < self.balance:
            self.balance=self.balance - (amount+sc)
            return True
        return False
    
class IMPSTransfer(FundTransfer):
    def __init__(self, account_number, balance):
        super().__init__(account_number, balance)
    def tranfer(self, amount):
        sc=amount * 0.02
        if (amount + sc) < self.balance:
            self.balance=self.balance - (amount+sc)
            return True
        return False
    

class RTGSTransfer(FundTransfer):
    def __init__(self, account_number, balance):
        super().__init__(account_number, balance)
    def tranfer(self, amount):
        if amount < self.balance and amount >= 10000:
            self.balance=self.balance - (amount)
            return True
        return False
    
def main():
    an=int(input('Enter the account number:'))
    bal=int(input('Enter the account balance:'))

    print('Enter Your choice:')
    print('1.NEFT\n2.IMPS\n3.RTGS\n')
    choice=int(input())
     
    if choice == 1:
        ref = NEFTTransfer(an,bal)
    elif choice == 2:
        ref = IMPSTransfer(an,bal)
    elif choice == 3:
        ref = RTGSTransfer(an,bal)
    else:
        print("INVALID CHOICE..")

    amt=int(input('Enter the amount to be transfered:'))

    if ref.validate(amt):
        if ref.tranfer(amt):
            print('Transfer occured successful..')
            print(f'Remaining Balance is {ref.balance}')
        else:
            print('Transfer could not be made..')
    else:
        print('Account Number or transfer amount seems to be wrong..')

if __name__ == '__main__':
    main()
