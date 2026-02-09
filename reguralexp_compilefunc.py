import re

text=['9100807646',
'9346797058',
'7842249144',
'9951633914']
p=re.compile(r"\b\d{5}[02468]\d{4}\b")
for i in text:
    if p.search(i) != None:
        print(i,"Valid")
    else:
        print(i,"Invalid")
