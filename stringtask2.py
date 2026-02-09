##program to reverse the second half of a string
s=input("Enter the string:")
s1=s[:len(s)//2:]
s2=s[len(s)-1:(len(s)//2)-1:-1]
print(s1+s2)