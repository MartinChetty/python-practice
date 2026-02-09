print("-----using def keyword------")
lst=list(map(int,input("Enter the list items:").split()))
def fun(x):
    return x**2
sq_lst=list(map(fun,lst))
print(sq_lst)
print()

print("-----using lambda keyword------")
sq_lst=list(map(lambda x : x**2,lst))
print(sq_lst)