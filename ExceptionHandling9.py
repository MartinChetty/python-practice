#Custom Exception..
class ItemNotInMenuError(Exception):
    pass

def menu(item):
    if item == 'pizza':
        print("Enjoy your pizza..")
    elif item == 'dosa':
        print("Enjoy your dosa..")
    elif item == 'biryani':
        print("Enjoy your biryani..")
    else:
        raise ItemNotInMenuError('Item not present in menu..')
def main():
    item=input("Enter the menu item:")
    try:
        menu(item)
    except ItemNotInMenuError as e:
        print(e)
         
main()