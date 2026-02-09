from collections import Counter
s='mississippi'
c=Counter(s)
print(c)
print()
#methods..
c=Counter(['a','a','b','c','b','c','b','b','a'])
print(c.elements())
print(list(c.elements()))
print(c.most_common())
print(c.most_common(1))
print()
#operations..
c1=Counter(a=4,b=3,c=2)
c2=Counter(a=3,b=2,c=1)
c3=c1+c2 #we can also do the sub but not mul and div
print(c3)
c3=c1 | c2 #union: it gives the max of each ele in the two counters..
print(c3)
c3=c1 & c2 #intersecton: it gives the min of each ele in the two counters..
print(c3)