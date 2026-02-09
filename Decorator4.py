def decorator(num):
    def power_of(ref):
        def wrapper(lst):
            lst=list(map(lambda x:x ** num,lst))
            ref(lst)
        return wrapper
    return power_of

@decorator(3)
def get_product(lst):
    p=1
    for i in lst:
        p *= i
    print(p)

#fun1=decorator(3)
#mod_get_prouct=fun1(get_product)
#mod_get_prouct([1,2,3])

get_product([1,2,3])
