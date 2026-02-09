#desc the word of the lenght and its ordered character in the given string..
lst=input("Enter the sentence:").lower().split()
d={}
for i in lst:
    if len(i) not in d:
        d[len(i)]=[]
        d[len(i)].append(i)
    else:
        d[len(i)].append(i)
sort_d=sorted(d.keys(),reverse=True)
print("The DESC word order are:")
for i in sort_d:
    for j in sorted(d[i]):
        print(j)
