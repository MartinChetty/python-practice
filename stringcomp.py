print("----all character is upper----")
s=input("Enter the string:")
s_upper=""
for i in s:
    if ord(i)>=97 and ord(i)<=122:
        s_upper += chr(ord(i)-32)
    else:
        s_upper += i
print(s_upper)
print(s.upper())
print()

print("----all character is lower----")
s=input("Enter the string:")
s_lower=""
for i in s:
    if ord(i)>=65 and ord(i)<=90:
        s_lower += chr(ord(i)+32)
    else:
        s_lower += i
print(s_lower)
print(s.lower())