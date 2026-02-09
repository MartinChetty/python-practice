#Union..
s1={1,2,3,4,5,6,7,8,9}
s2={11,12,13,14,15,16,17,18,19}
s3=s1 | s2 
s4=s1.union(s2)
print(s1)   
print(s2)   
print(s3)
print(s4)        
print("----------------------------------")

#Intersection..
s1={1,2,3,4,5,6,7,8,9}
s2={2,4,6,8,10}
s3=s1 & s2
s4=s1.intersection(s2)
print(s1)
s1.intersection_update(s2)
print(s1)
print(s2)
print(s3)
print(s4) 
print("----------------------------------")

#Difference..
s1={1,2,3,4,5,6,7,8,9}
s2={2,4,6,8,10}
s3=s1-s2
s4=s1.difference(s2)
print(s1)
s1.difference_update(s2)
print(s1)
print(s2)
print(s3) 
print(s4) 
print("----------------------------------")

#Symmetric difference..
s1={1,2,3,4,5,6,7,8,9}
s2={2,4,6,8,10}
s3=s1^s2
s4=s1.symmetric_difference(s2)
print(s1)
s1.symmetric_difference_update(s2)
print(s1)
print(s2)
print(s3)
print(s4) 
print("----------------------------------")
 