'''lst1=[2,3,4,5,7]
lst2=[9,8,7,6,5]
res=list(zip(lst1,lst2))
print(res)
for i,j in zip(lst1,lst2):
    print(i,j)'''

##examle problem..
lst1=['A','app','','da','kee','t','doc','a']
lst2=['n','le','a','y','ps','he','tor','way']
print(' '.join([i+j for i,j in zip(lst1,lst2)]))
#for i,j in zip(lst1,lst2):
#    res.append(i+j)
#print(' '.join(res)) 