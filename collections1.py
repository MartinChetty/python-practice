from collections import ChainMap

clothes={'shirts':100,'pants':85,'blazers':35}
ele={'mobiles':150,'computers':40,'AC':60}
food={'milk':200,'chips':180,'biscuits':280}

'''inv = {**clothes,**ele,**food}
print(inv)

print(inv['computers'])
#It will not connected to the real cloth dict..
inv['shirts']=95
print(inv)
print(clothes)
print()'''
##By using chainMap class 
inv=ChainMap(clothes,ele,food)
#print(inv)
#It is being connected to the real cloth dict..
inv['shirts']=95
print(inv)
print(clothes)
print("---------------------------")
#By adding any value to the dict the chainmap automatically initialize the firsr dict..
inv['jeans']=55
print(inv)
print(clothes)
##be careful..
inv['laptops']=150
print(inv)
print(ele)