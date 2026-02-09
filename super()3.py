#super() using in Multilevel Inheritance..
class A:
    def fun(self):
        print('A')
class B(A):
    def fun(self):
        #super(B,self).fun()
        print('B')
class C(B):
    def fun(self):
        super(B,self).fun()
        super(C,self).fun()
        print('C')
c=C()
c.fun()        