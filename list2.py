lst=[10,20,30,40,50,60,70,80,90,100]
print(lst[::])
print(lst[1:5])
print(lst[::2])
print(lst[-2:-5:-1])
print(lst[::-1])

##for-loop in list
for i in lst:    #value based
    print(i)

for j in range(0,len(lst)):   #index based
    print(lst[j])