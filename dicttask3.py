#print the kth non repeating character in the given string..
'''lst=input("Enter the string:")
k=int(input("Enter the kth Integer:"))
d={}
for i in lst:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
count=0
for i in d:
    if d[i]==1:
        count+=1
        if k==count:
            print("The kth non repeating character is:",i)
            break'''

#count the occurence of the each word in the given sentence..
import re
s=input("Enter the sentence:").upper()
s=re.sub(r'[.,?!]','',s)
lst=s.split()
d={}
for i in lst:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
for i in d:
    print(i,d[i])