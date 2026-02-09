class ContactList(list):      #this class is called as extending builtin classes..
    def display_all_contacts(self):
        for i in self:
            i.display()
    def search_contact(self,name):
        for i in self:
            if i.name==name:
                return 'Contact Found..'
        return 'Contact Not Found..'

class Contact:
    all_contacts=ContactList()
    def __init__(self,name,email):
        self.name=name
        self.email=email
        Contact.all_contacts.append(self)
    def display(self):
        print(self.__dict__)

def main():
    c1=Contact('Marty','marty@example.com')
    c2=Contact('Dany','dany@example.com')

    '''print(Contact.all_contacts)
    for i in Contact.all_contacts:
        i.display()'''
    
    Contact.all_contacts.display_all_contacts() 

    '''name='Marty'
    for i in Contact.all_contacts:
        if i.name==name:
            print('Contact Found..')'''
    
    print(Contact.all_contacts.search_contact('Marty'))

if __name__=='__main__':
    main()
        