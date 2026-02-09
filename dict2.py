##dictionary modification..
'''d={1:'a',2:[10,20,30]}
print(d[1])
x=d[1]
print(x)
x='b'
print(d[1])
print(x)
print("---------------------")
print(d[2])
l=d[2]
print(l)
l.append(40)
print(d[2])
print(l)'''

##Ways of accessing the elements in dict..
#1.Keys..
d={1:'c',2:'java',3:'python',4:'c++',5:'golang'}
print(d.keys())
print(list(d.keys())) 
for i in d.keys():
    print(i) 
print("-----------------------")
#2.values..
print(d.values())
print(list(d.values()))
for i in d.values():
    print(i) 
print("-----------------------")
#3.items..
print(d.items())
print(list(d.items()))
for i in d.items():
    print(i)
for i,j in d.items(): #Unpacking
    print(i,j)