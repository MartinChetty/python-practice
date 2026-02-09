#print the mobile number associated with the name,
#if name is not among the entry display 'contact not found'
n=int(input("Enter the no.of contacts you want to entry:"))
d={}
print("Enter the",n,"contacts, name space mobile number:")
for i in range(n):
    lst=input().split()
    d[lst[0].lower()]=lst[1]
s=int(input("How many searches:"))
for i in range(1,s+1):
    print(i,"search:")
    name=input().lower()
    if name in d:
        print("mob:",d[name])
    else:
        print("No contact found..")
