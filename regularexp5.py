import re

'''text="If foot becomes feet tooth becomes teeth"
regex=r"[aeiou]{2}" 
lst=re.findall(regex,text)
print(lst)
print("No.of occurences:",len(lst))
print()

text="Only the weak wait for the week to end"
regex=r"we[ae]k" 
lst=re.findall(regex,text)
print(lst)
print("No.of occurences:",len(lst))
print()'''

text='''abcpqrxyz
pqrxyzabc
pqrabcxyz
abc'''
regex=r"\babc\b"
lst=re.findall(regex,text)
print(lst)
regex=r"\babc"
lst=re.findall(regex,text)
print(lst)
regex=r"abc\b"
lst=re.findall(regex,text)
print(lst)
regex=r"\Babc\B"
lst=re.findall(regex,text)
print(lst)