##print and give me the first and last word in the sentence..
import re
'''
text=input("Enter the sentence:")
regex=r"^[a-zA-Z]+"
match=re.search(regex,text)
print("The first word in the sentence:",match.group())
regex=r"[a-zA-Z]+$"
match=re.search(regex,text)
print("The last word in the sentence:",match.group())'''

##print the word that exist in four letters
'''text=input("Enter the sentence:")
regex=r"\b[a-zA-Z]{4}\b"
lst=re.findall(regex,text)
print(lst)'''

##scan and tell me the valid email id or not

text='''marty@gmail.com
marty@@gmail.com
marty_xyz@gmail.com
marty?>@gmail.com
marty-123@gmail.com
marty@yahoo.com
marty@outlook.com
marty@hotmail.com'''

'''regex=r"([a-zA-Z0-9_$\-]+)@([a-zA-Z]+.com)"
lst=re.findall(regex,text)
print(lst)
print()
match=re.search(regex,text)
print(match.group(0))
print(match.group(1))
print(match.group(2))
print()
itr=re.finditer(regex,text)
for m in itr:
    print(m.group(0))
    print(m.group(1))
    print(m.group(2))
print()'''
regex1=r"@[a-zA-Z]+.com"
s=re.sub(regex1,"@rooman.com",text)
print(s)