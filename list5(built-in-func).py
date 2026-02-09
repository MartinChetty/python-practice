lst=[10,20,30,40,50,60,70,80,90,100]
print(len(lst))
print(max(lst))
print(min(lst))
print(sum(lst))

for i in range(len(lst)):
    print(i,lst[i])
print("-----------------------")
for i,j in enumerate(lst):
    print(i,j)
print()
##list methods..
lst=[10,20,30,40,50,60,70,80,90,20]
print(lst.count(20))
print(lst.index(40))
print(lst.index(20))
print(lst.index(20,2,10))
lst.clear()
print(lst)