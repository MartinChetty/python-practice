import copy

'''lst1=[10,20,30,40,50]
lst2=lst1[:]
print(lst1)
print(lst2)
print(lst1 is lst2)
print()

lst2=list(lst1)
print(lst1)
print(lst2)
print(lst1 is lst2)'''

##shallow copy..
print("---This is shallow copy---")
lst1=[[10,20],[30,40]]
lst2=list(lst1)
print(lst1)
print(lst2)
print(lst1 is lst2)
lst1.append([50,60])
print(lst1)
print(lst2)
lst1[1][0]=300
print(lst1)
print(lst2)

##deep copy..
print("---This is deep copy---")
lst1=[[10,20],[30,40]]
lst2=copy.deepcopy(lst1)
print(lst1)
print(lst2)
print(lst1 is lst2)
lst1.append([50,60])
print(lst1)
print(lst2)
lst1[1][0]=300
print(lst1)
print(lst2)