import math
'''name=input("Enter the name:")
place=input("Enter the place:")
s="Hello {},How is the weather in {}".format(name,place)
print(s)

s="{} {} {} {} {} {}".format(10,20,30,40,50,60)
print(s)

##format specification..
print("{0:*<11}".format(999)) #left alignment 
print("{0:*^11}".format(999)) #center alignment
print("{0:*>11}".format(999)) #right alignment'''

s="{0:010.4f}".format(math.pi) #fixed point notation
print(s)
earth_weight=597600000000000000000000 #exponent notation
s="{0:.3e}".format(earth_weight)
print(s)