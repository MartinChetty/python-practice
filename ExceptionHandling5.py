#Raise Keywords..
'''def validate(mob):
    if len(mob) == 10:
        print("Valid Mobile Number..")
    else:
        raise ValueError
def main():
    mob=input("Enter the mobile number:")
    validate(mob)
main()'''

def menu(item):
    if item == 'pizza':
        print("Enjoy your pizza..")
    elif item == 'dosa':
        print("Enjoy your dosa..")
    elif item == 'biryani':
        print("Enjoy your biryani..")
    else:
        raise NameError
def main():
    item=input("Enter the menu item:")
    menu(item)
main()
