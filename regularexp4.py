import re

text3="My name is MARTIN and this is my number: 9006612345"
regex=r"[a-zA-Z0-9]"  #also use '\w'
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"[^a-zA-Z0-9]"   #also use '\W'
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"[0-9]"  #also use '\d'
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"[^0-9]"  #also use '\D'
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"\s" 
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"\S" 
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"\b"  
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))
print()
regex=r"\B"  
lst=re.findall(regex,text3)
print(lst)
print("No.of occurences:",len(lst))