##namedtuple
'''from collections import namedtuple

S=namedtuple('Students',('name','age','stream','avg'))
s1=S('Marty',22,'CSE',98)
print(s1)
print(s1[0])
print(s1.name)
print()'''
##deque
from collections import deque

#lst=[10,20,0,40]
#lst.append(50)
#lst.insert(0,99)
#print(lst) 

dq=deque([10,20,30,40])
dq.append(50)
dq.appendleft(99)
print(dq)