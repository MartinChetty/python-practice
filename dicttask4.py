#print the highest marks of every person..
'''lst=input("Enter the name space marks to the list:").split(",")
d={}
for i in lst:
    t=i.split()
    if t[0] not in d:
        d[t[0]]=t[1]
    else:
        if t[1] > d[t[0]]:
            d[t[0]]=t[1]
for i in d:
    print(i,d[i])'''

#inverse the dictionary in such a way keys becomes values and values becomes keys..
d={1:'A',2:'B',3:'A',4:'B',5:'B',6:'C'}
print(d)
res={}
for i in d:
    if d[i] not in res:
        res[d[i]]=[]
        res[d[i]].append(i)
    else:
        res[d[i]].append(i)
print(res)