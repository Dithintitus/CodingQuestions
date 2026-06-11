class A:
    c=120
    def __init__(self,v,u):
        self.a=v 
        self.b=u
    def qwer(self):
        print("Hello ",self.a,A.c)
    def asd(self):
        print("HI",self.a,self.b,x)
        return A.c+self.a 
class B:
    def __init__(self,v,u):
        self.a=v 
        self.b=u 
    def qwer(self,x):
        print("Hey",self.a+x)
        return 20

x=A(10,20)
y=B(100,200)
print(y.qwer(15)+A.asd(x))

