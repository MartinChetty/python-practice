s=''' "pratice" makes 'perfect' '''
print(s)
print()

s="python"
print(s,s[0])

for i in s:
    print(i)
print()

s1="Hello"
s2="World"
print(s1,id(s1))
print(s2,id(s2))
print(s1[4],id(s1[4]))
print(s2[1],id(s2[1]))
print()


s1,s2="P","P"
print(s1,id(s1))
print(s2,id(s2))
print()

##String Slicing..
s="Martin John Chetty"
print(s)
print(s[::])
print(s[0:6:])
print(s[0:11:2])
print(s[::-1])
print(s[5::-1])  
print()

s="Gudio Van Rossum"
print(s[-1:-7:-1])