##meta characters...
import re

text="python is super cool."
regex=r"."
lst=re.findall(regex,text)
print(lst)

regex=r"\."
lst=re.findall(regex,text)
print(lst)

regex=r"python|super"
lst=re.findall(regex,text)
print(lst)
print()
text1="a whole hole is not a wwwhole"
regex1=r"w*hole"
lst1=re.findall(regex1,text1)
print(lst1)

regex1=r"w?hole"
lst1=re.findall(regex1,text1)
print(lst1)

regex1=r"w+hole"
lst1=re.findall(regex1,text1)
print(lst1)
print()

text2="I know that no one is there in the school now"
regex2=r"k?now?"
lst2=re.findall(regex2,text2)
print(lst2)
print("No.of occurences:",len(lst2))