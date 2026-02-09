lst=list(map(int,input("Enter the list items: ").split()))
'''def fun(x):
    if x%2==0:
        return True
    else:
        return False
evn_lst=list(filter(fun,lst))'''

evn_lst=list(filter(lambda x : x%2==0,lst))
print("even list number:",evn_lst)
odd_lst=list(filter(lambda x : x%2!=0,lst))
print("odd list number:",odd_lst)