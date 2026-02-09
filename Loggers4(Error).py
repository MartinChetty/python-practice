import logging

logging.basicConfig(filename="log.txt",level=logging.ERROR,filemode='r+')
def div():
    try:
        num=int(input('Enter the numerator:'))
        den=int(input('Enter the denominator:'))
        q=num/den
        print(q)
    except:
        logging.error('Exception Occured..',exc_info=True)
def main():
    div()
main()