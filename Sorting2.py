#Selection Sorting..
lst=[60,30,10,50,20,40]
print("Before Sorting:",lst)
for i in range(0,len(lst)-1):
    for j in range(i+1,len(lst)):
        if lst[j]<lst[i]:
            lst[i],lst[j]=lst[j],lst[i]
print("After sorting:",lst)