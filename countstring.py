s=input("Enter the string:")
low_count,up_count=0,0
num_count,sp_count=0,0
for i in s:
    if i.islower():
        low_count += 1
    elif i.isupper():
        up_count += 1
    elif i.isnumeric():
        num_count += 1
    else:
        sp_count += 1
print("Lowercase count=",low_count)
print("Uppercase count=",up_count)
print("Numberic count=",num_count)
print("Special character count=",sp_count)