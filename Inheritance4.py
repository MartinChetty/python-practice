#Example for multiple Inheritance..
class A:
    def fun(self):
        print('A')
class B:
    def fun(self):
        print('B')
class C:
    def fun(self):
        print('C')
class D:
    def fun(self):
        print('D')
class E(A,B):
    def fun(self):
        print('E')
class F(C,D):
    def fun(self):
        print('F')
class G(E,F):
    def fun(self):
        print('G')

help(G)