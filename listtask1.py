##sum of sublist..
'''lst=input("Enter the list between []:")
lst=eval(lst)
start=int(input("Enter the start index:"))
stop=int(input("Enter the stop index:"))
sum=sum(lst[start:stop+1])
print("The sublist sum is:",sum)'''

##append the element which is not present in the primary list
lst1=list(map(int,input("Enter the list1 elements:").split()))
lst2=list(map(int,input("Enter the list2 elements:").split()))
for i in lst2:
    if i not in lst1:
        lst1.append(i)
print("The list1 elements after appending:",lst1)  