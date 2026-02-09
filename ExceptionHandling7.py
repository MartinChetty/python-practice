def fun(x):
    try:
        res=100/x
        print('inside try..')
    except:
        print('inside except..')
    else:
        print('inside else..')
    finally:
        print('inside finally..')

def main():
    x=int(input('Enter x:'))
    fun(x)

main()
