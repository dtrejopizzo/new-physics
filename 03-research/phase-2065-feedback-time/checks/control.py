from fractions import Fraction as Q
def f(x):return Q(str(x))
class I:
    def __init__(self,l,h=None):
        self.l=l
        self.h=l if h is None else h
    def __add__(x,y):
        y=box(y)
        return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x):return I(-x.h,-x.l)
    def __sub__(x,y):return x+(-box(y))
    def __rsub__(x,y):return box(y)+(-x)
    def __mul__(x,y):
        y=box(y)
        v=[a*b for a in (x.l,x.h) for b in (y.l,y.h)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=box(y)
        assert y.l>0
        return x*I(1/y.h,1/y.l)
def box(x):return x if isinstance(x,I) else I(Q(x))
def show(name,x):print(name,int(x.l*10**9),1+int(x.h*10**9))
b=f(.054);j=1-b
s=I(f(.193429),f(.193435))/2
u=s/2
a=I(f(.017143),f(.017145))/4
w=a
def run(e):
    p=b*e;C=p*(1-p);t=s*e/(2*C)
    X=Y=Z=J=loss=fixed=0
    for z,B in [(-1/j,j),(1/b,b)]:
        A=1+(1-2*p)*t+u*z
        v=w*z;D=A*A-t*t
        h=e*a/(C*A);g=-t*v/D
        slope=g/h
        assert max(abs(slope.l),abs(slope.h))<f(.4)
        r=f(.04) if z<0 else f(-.37)
        fixed+=B*2*C*A*D*(h*r-g)*(h*r-g)/(A*A+D*r*r)
        X+=B*(A-t)*g*g;Y+=B*(A-t)*g*h;Z+=B*(A-t)*h*h
        J+=B*((1-p)*v*v/(A-t)+p*v*v/(A+t)+2*C*A*h*h)
        loss+=B*2*C*D/A*g*g
    gap=2*C*(X*Z-Y*Y)/(X+Z)
    assert gap.l>0
    return J,J-gap,J-loss,J-fixed
_,upper,lower,_=run(Q(1))
high=run(f(.998))[3]
low=run(f(.993))[0]
assert 1-f(.85)/425>=f(.998) and 1/(1+f(.6)/80)<f(.993)
for name,x in [('immediate X',lower),('immediate ceiling',upper),('paid high',high),('wait ceiling low',low)]:show(name,x)
assert low.h<lower.l<upper.h<high.l
C=b*j;t=s/(2*C);A=1+(1-2*b)*t
B=s*s*w*w/(2*C*C*A*(A*A-t*t))
P=2*b+s
K=4*a*a*P/((P-2*b*(b+s))*(P-2*b*(b+s)))
def atan(n,m):return sum(Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(m))
assert f(3.14159)<16*atan(5,8)-4*atan(239,5)<16*atan(5,9)-4*atan(239,4)<f(3.14160)
ratio=2*B/(I(Q(314159,100000),Q(314160,100000))*K)
show('critical scaled delay',ratio)
