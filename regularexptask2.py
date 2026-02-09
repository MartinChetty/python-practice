import re

'''text=input("Enter yout dateofbirth:")
regex=r"[/:-]"
lst=re.split(regex,text)
print(lst)'''

##program to print the name and age
user_data='''marty@outlook.com 2002-11-4 MALE
dany@gmail.com 2004-7-25 MALE
eshu@yahoo.com 2005/7/21 MALE
pragu@outlook.com 2003:5:18 FEMALE
jeni@gmail.com 2000:09:11 FEMALE'''

regex=r"(\w+)@\w{3,}\.\w{2,} (\d{4}[-:/]\d{1,2}[-:/]\d{1,2})"
itr=re.finditer(regex,user_data)

for m in itr:
    name=m.group(1)
    dob=m.group(2)
    lst=re.split(r"[-:/]",dob)
    print(name,"age=",2025-int(lst[0]))