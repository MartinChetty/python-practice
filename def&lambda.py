##By using def function..
print("-----using def keyword-----")
def power_of(num,pow):
    return num**pow
res=power_of(2,5)
print(res)
res1=power_of(3,2)
print(res1)


##By using lambda function..
print("-----using lambda keyword------")
res=(lambda num,pow : num**pow)(2,5)
print(res)
res1=(lambda num,pow : num**pow)(3,2)
print(res1)
print()

print("-----using def keyword------")
def quotient(num,den):
    return num/den
res=quotient(100,2)
print(res)
res1=quotient(10,2)
print(res1)
print()

print("-----using lambda keyword------")
fun=lambda num,den : num/den
res=fun(100,2)
print(res)
res1=fun(10,2)
print(res1)
print()

##function return another function
def fun1(num):
    return lambda x : x*num
#res=fun1(2)(5)
#print(res)
fun2=fun1(5)
print(fun2(4))