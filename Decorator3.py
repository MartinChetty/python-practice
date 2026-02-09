def power_of(ref):

    def wrapper(lst):
        lst=list(map(lambda x:x**2,lst))
        ref(lst)
    return wrapper

@power_of
def get_product(lst):
    p=1
    for i in lst:
        p *= i
    print(p)

#mod_get_product=power_of(get_product)
#mod_get_product([1,2,3,4,5])
get_product([1,2,3,4,5])