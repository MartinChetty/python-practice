s1="STAY HOME stay safe"
s2=s1.swapcase()
print(s1)
print(s2)
s3=s1.title()
print(s3)
print("python".capitalize())
print()

##string translation
s=input("Enter the string:")
table=s.maketrans("aeiou","AEIOU","0123456789")
s_table=s.translate(table)
print(s_table)
