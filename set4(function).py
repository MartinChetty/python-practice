#subset..
s1={1,2,3,4,5,6,7,8,9}
s2={2,4,6,8}
s3=s2 <= s1
s4=s2.issubset(s1)
print(s3)   
print(s4)  
print("-----------------------")

#Superset..
s1={1,2,3,4,5,6,7,8,9}
s2={2,4,6,8}
s3=s1 >= s2
s4=s1.issuperset(s2)
print(s3)   
print(s4)
print("-----------------------")

#Disjoint..
s1={1,2,3,4,5,6,7,8,9}
s2={22,44,66,88}
s3=s1.isdisjoint(s2)
s4=s2.isdisjoint(s1)
print(s3) 
print(s4) 