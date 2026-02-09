from functools import reduce

lst=list(map(int,input("Enter the list items: ").split()))
'''def fun(x,y):
    return x+y
res=reduce(fun,lst)'''
res=reduce(lambda x,y : x+y,lst)
print("By addition, list reduce to:",res)
res=reduce(lambda x,y : x*y,lst)
print("By multiplication, list reduce to:",res)