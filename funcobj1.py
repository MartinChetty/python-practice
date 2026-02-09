#multiple functions refering to one address..
'''def fun1():
    print("inside fun1()")
fun1()
print(fun1)
fun2=fun1
fun2()
print(fun2)'''

#Function is passing input to another function..
'''def alpha(ref):
    print("Inside Alpha()")
    ref()
def beta():
    print("Inside Beta()")
alpha(beta)'''

#fucntion passing output to another function..
def get_sum(lst):
    print(sum(lst))
def get_product(lst):
    p=1
    for i in lst:
        p *= i
    print(p)
def fun(choice):
    if choice == 'sum':
        return get_sum
    else:
        return get_product
fun1=fun('sum')
fun1([10,20,30,40])
fun2=fun('product')
fun2([10,20,30,40])
