def outer(ref):

    def wrapper(a,b):
        if b == 0:
            print("please provide a non zero denominator..")
        else:
            ref(a,b)
    return wrapper
@outer
def div(a,b):
    print(a/b)

#mod_div=outer(div)
#mod_div(10,2)
#mod_div(10,0)

div(10,2)
div(10,0)
