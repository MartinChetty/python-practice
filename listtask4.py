##count the no.of vowels..
'''s=input("Enter the string:")
vowel_s="aeiouAEIOU"
res=[i for i in s if i in vowel_s]

#for i in s:
#    if i in vowel_s:
#        res.append(i)
print("The no.of vowels is:",len(res))'''

##finding pairs from the two lists..
'''lst1=list(map(int,input("Enter the list1 elements:").split()))
lst2=list(map(int,input("Enter the list2 elements:").split()))
result=[(i,j) for i in lst1 for j in lst2 if i!=j]
#for i in lst1:
#    for j in lst2:
#          if i!=j:
#            result.append((i,j))
print("The pairs are:",result)'''

##print the numbers and its cube till N
n=int(input("Enter N:"))
res=[(i,i**3) for i in range(1,n+1)]
#for i in range(1,n+1):
#    res.append((i,i**3))
print(res)