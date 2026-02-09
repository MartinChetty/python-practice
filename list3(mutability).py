lst=[10,20,30,40,50,60]
lst.append(70)
print(lst)
'''lst += [80,90,100]
print(lst)'''
lst.extend([80,90,100])
print(lst)
lst.insert(2,99)
print(lst)
lst[2]=300
print(lst)
lst[2:9]=[500]
print(lst)
lst[2:4]=[99,88,77]
print(lst)
lst[::2]=[99,99,99]
print(lst)
lst.remove(99)
print(lst)
while 99 in lst:
    lst.remove(99)
print(lst)
lst.pop()
print(lst)
lst.pop(0)
print(lst)
print()

lst=[10,20,30,40,50,60,70,80,90,100]
del lst[2]
print(lst)
del lst[2:8]
print(lst)
print()

lst=[10,20,30,40,50,60,70,80,90,100]
del lst[::2]
print(lst)
lst=[10,20,30,40,50,60,70,80,90,100]
del lst[-4:-9:-1]
print(lst)