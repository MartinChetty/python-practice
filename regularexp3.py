import re

text='''gogle
google
gooogle
goooogle
gooooogle
goooooogle
gooooooogle'''
regex=r"go{2,5}gle"
lst=re.findall(regex,text)
print(lst)
print("No.of occurences:",len(lst))
print()

text1="python has nothing to do with the snake python"
regex=r"^python"
match=re.search(regex,text1)
print(match)
regex=r"python$"
match=re.search(regex,text1)
print(match)
print()

text2="python java ai data science"
regex=r"[aeiou]"
lst=re.findall(regex,text2)
print(lst)
print("No.of occurences:",len(lst))
regex=r"[^aeiou]"
lst=re.findall(regex,text2)
print(lst)
print("No.of occurences:",len(lst))
print()
