import re

text="python is super easy"
regex=r"super"
print("---by using match function---")
print(re.match(regex,text))
print("---by using search function---")
match=re.search(regex,text)
print(match)
print(match.span())
print(text[match.start():match.end():])