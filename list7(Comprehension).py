'''lst=list(map(int,input("Enter the list elements:").split()))
sq_lst1=[i**2 for i in lst]
sq_lst2=[i**2 for i in lst if i%2==0]
sq_lst3=[i**2 for i in lst if i%2!=0]
print(lst)
print(sq_lst1)
print(sq_lst2)
print(sq_lst3)'''

##if else 
lst=list(map(int,input("Enter the list element:").split()))
res=[i*i if i%2==0 else i+i for i in lst]
print(lst)
print(res)