##print the given string for the substring t0 given length
s=input("Enter the String:")
n=int(input("Give the word length:"))
for i in range(0,len(s)-(n-1)):
    print(s[i:i+n])
print()

##print all the character of a string except the first and last character
s=input("Enter the string:")
print(s[1:len(s)-1])
print()

##print all the character of a string in reverse order except the first and last character
s=input("Enter the string:")
print(s[-2:-len(s):-1])
print(s[len(s)-2:0:-1])