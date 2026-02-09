d={2:45,1:92,16:64,22:56,18:72,26:88}
print(d)
print(d[22])
print(26 in d) 
print("-------------------------")

#Adding an elements..
dict={1:'c',2:'java',3:'python',4:'c++'}
print(dict)
dict[5]='golang'
print(dict)
print("-------------------------")

#adding an multiple elements..
dict.update({6:'c#',7:'javascript'})
dict.update(seven='ruby')
print(dict) 
print("---------------------------")

#modifying elements..
dict[2]='python'
print(dict)
print("---------------------------")

#delete an elements..
dict.pop(3)
dict.popitem()
print(dict) 
del dict[4]
print(dict) 
print(dict.pop(99,'Not Found..'))
dict.clear()
print(dict)
 