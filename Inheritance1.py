#Single Inheritance..
class Alpha(object):
    def fun(self):
        print("Alpha class fun()..")

class Beta(Alpha):
    pass

b=Beta()
b.fun()
print(dir(Alpha))