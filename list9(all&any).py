'''lst=[10,20,30,40,50,60,70]

print(all([i>0 for i in lst]))
print(any([i>0 for i in lst]))
print("-----------------")
lst=[10,20,30,-40,50,60,70]

print(all([i>0 for i in lst]))
print(any([i>0 for i in lst]))
print("-----------------")
lst=[-10,-20,-30,-40,-50,-60,-70]

print(all([i>0 for i in lst]))
print(any([i>0 for i in lst]))'''

##example problem..
lst=[45,55,67,88,99,25]
print(all([i>35 for i in lst]))

lst=[88,99,45,66,33,15]
print(any([i>70 for i in lst])) 