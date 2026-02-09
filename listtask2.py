##Insert an element at right position within the sorted list..
lst=eval(input("Enter the list elements between []:"))
n=int(input("Enter the element to be inserted:"))
print("Before the insertion:",lst)
for i in range(len(lst)):
    if n<lst[i]:
        lst.insert(i,n)
        break
print("After the insertion:",lst)

##sum of min and max of a list..
lst=list(map(int,input("Enter the list elements:").split()))
minimum=lst[0]
maximum=lst[1]
for i in range(1,len(lst)):
    if lst[i]<minimum:
        minimum=lst[i]
    elif lst[i]>maximum:
        maximum=lst[i]
print("Tne minimum value is:",minimum)
print("The maximum value is:",maximum)
print("The sum of min and max of a list is:",minimum+maximum)