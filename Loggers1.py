import logging

def sum_even(lst):
    logging.info('sum_even() started execution..')
    sum=0
    for i in lst:
        if i%2==0:
            sum = sum+i
    logging.info('sum_even() finished execution..')
    return sum
def main():
    logging.basicConfig(filename='log.txt',level=logging.INFO) 
    logging.info('main() started execution..')
    lst=list(map(int,input('Enter the list items:').split()))
    logging.info('input taken from user..')
    logging.info('calling sum_even()')
    res=sum_even(lst)
    logging.info('result of sum_even() collected..')
    print(res)
    logging.info('main() finished execution..')

main()
