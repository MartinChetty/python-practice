#Multilevel Inheritance..
class Alpha:
    def fun1(self):
        print("Inside Alpha fun1()..")
class Beta(Alpha):
    def fun2(self):
        print("Inside Beta fun2()..")
class Gamma(Beta):
    pass
g=Gamma()
g.fun1()
g.fun2()
print(dir(Gamma))