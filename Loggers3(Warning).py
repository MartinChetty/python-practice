import logging

logging.basicConfig(filename="log.txt",level=logging.WARNING)
def validate(num):
    if len(num) == 10:
        print("Valid Mobile Number..")
    else:
        logging.warning('Mobile Number Validation Failed..')
        print("Invalid Mobile Number..")

def main():
    num=input('Enter Mobile Number:')
    validate(num)

if __name__ == '__main__':
    main()