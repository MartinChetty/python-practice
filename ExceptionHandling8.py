#Custom Exception..
class InvalidMobileNumberError(Exception):
    pass

def validate(mob):
    if len(mob) == 10:
        print("Valid Mobile Nunber..")
    else:
        raise InvalidMobileNumberError('Enter 10 digit Mobile Number..')
    
def main():
    mob=input('Enter Mobile Number:')
    validate(mob)
main()