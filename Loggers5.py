import logging

logging.basicConfig(filename="log.txt",level=logging.ERROR,filemode='w',\
                    format='%(levelname)s:%(name)s:%(asctime)s:%(filename)s:%(msg)s')

def fun():
    lst=[0,20,30,40,50]
    d={1:'c',2:'java',3:'python',4:'c++'}
    try:
        r=int(input('Enter the rank of the language:'))
        print(d[r])
        num=int(input('Enter the index of the numerator:'))
        den=int(input('Enter the index of the denominator:'))
        print(lst[num]/lst[den])
    except KeyError:
        print('key does not exist..')
    except IndexError:
        print('Index out of bounds..')
    except ZeroDivisionError:
        print('Division by zero..')
    except:
        print('hey, some issue occured!')
        logging.error('Exception Occured..',exc_info=True)
def main():
    fun()
main()