#count the occurence of each character in the given strings..
'''s=input("Enter a word:").upper()
d={}
for i in s:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
print("Character Occurence:")
for i,j in d.items():
    print(i,"-",j)
n=int(input("Enter the number to check the greater value character:"))
print("The character which is greater than or equal to",n,"is:")
for i in d:
    if d[i] >= n:
        print(i)'''

#count the total no.of pairs..
lst=list(map(int,input("Enter the list of integers:").split()))
d={}
count=0
for i in lst:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
for i in d.values():
    count += i//2
print("The count of total no.of pairs:",count)