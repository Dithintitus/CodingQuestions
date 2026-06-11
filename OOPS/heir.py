class A:
    def __init__(self,a):
        self.a=a 
    def asd(self):
        print("HI")
    def qwer(self):
        print("HELLO")
class B(A) :
    def zxc(self):
        print("ZIGA",self.a)
x=A(20)
y=B(30)
y.asd()
y.qwer()
y.zxc()

