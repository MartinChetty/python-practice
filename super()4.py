#super() using in Multiple Inheritance..
class A:
    def fun(self):
        print('A')
class B:
    def fun(self):
        print('B')
class C(A,B):
    def test(self):
        super().fun()
        print('C')
c=C()
#help(c)
c.test() #using the rule of MRO