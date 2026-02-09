'''def outer():
    x=99
    def inner():
        print(x)
    return inner
fun=outer()
del outer
fun()
#outer()'''

def outer():
    x=99
    def inner1():
        y=88
        def inner2():
            print(x)
            print(y)
        return inner2
    return inner1

fun1=outer()
fun2=fun1()
fun2()
del outer
del fun1
fun2()