#Multiple Inheritance..
'''class Alpha:
    def fun1(self):
        print("Alpha class fun1()..")
class Beta:
    def fun2(self):
        print("Beta class fun2()..")
class Gamma(Alpha,Beta):
    pass
g=Gamma()
g.fun1()
g.fun2()
print(dir(Gamma))'''

#Diamond Problem.. (AMBIGUITY)
class Alpha:
    def fun1(self):
        print("Alpha class fun1()..")
class Beta:
    def fun1(self):
        print("Beta class fun1()..")
class Gamma(Alpha,Beta):
    pass
g=Gamma()
g.fun1()
# Three ways for finding the method resolution order..
#help(Gamma) 
#print(Gamma.__mro__)
#print(Gamma.mro())
