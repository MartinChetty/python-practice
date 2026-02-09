##check if the expression contains balanced paranthesis..
'''s=input("Enter an expression with brackets:")
lst=[]
for i in s:
    if i=='[' or i=='(' or i=='{':
        lst.append(i)
    elif i==']' and lst[-1]=='[':
        lst.pop()
    elif i==')' and lst[-1]=='(':
        lst.pop()
    elif i=='}' and lst[-1]=='{':
        lst.pop()
if len(lst) == 0:
    print("Expression is balanced..")
else:
    print("Expression is not balanced..")'''

##comparisons of lists..
lst1=list(map(int,input("Enter the list1 elemnts:").split()))
lst2=list(map(int,input("Enter the list2 elemnts:").split()))
print("If the two lists are equal elements:",lst1 == lst2)
print("If the two lists are not equal elements:",lst1 != lst2)
print("If the list1 is greater than list2:",lst1 > lst2)
print("If the list2 is greater than list1:",lst2 > lst1)
print("If the list1 is less than list2:",lst1 < lst2)
print("If the list2 is less than list1:",lst2 < lst1)
