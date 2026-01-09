import math

class C:
    def __init__(self, x, y):
        self.x=x
        self.y=y
    def m1(self):
        if self.x==0 or self.y==0: return 0
        if self.x>0 and self.y>0: return 1
        if self.x<0 and self.y>0: return 2
        if self.x<0 and self.y<0: return 3
        if self.x>0 and self.y<0: return 4
    def m2(self,a,b):
        test1=C(a,b)
        test2=C(self.x, self.y)
        if test1.m1()==test2.m1():
            del test1
            del test2
            return True
        del test1
        del test2
        return False
    def m3(self,a,b):
        if math.sqrt(math.pow(self.x-a,2)+math.pow(self.y-b,2))>5:
            return True
        return False
    


if __name__== "__main__":
    print("works")
    p=C(2,3)
    print(p.m1())
    print(p.m2(7,4))
    print(p.m3(4,7))


    